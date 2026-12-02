package ai.paygrove.wallet

import android.content.Context
import org.bitcoindevkit.Address
import org.bitcoindevkit.Amount
import org.bitcoindevkit.ChainPosition
import org.bitcoindevkit.Descriptor
import org.bitcoindevkit.DescriptorSecretKey
import org.bitcoindevkit.EsploraClient
import org.bitcoindevkit.FeeRate
import org.bitcoindevkit.KeychainKind
import org.bitcoindevkit.Mnemonic
import org.bitcoindevkit.Network
import org.bitcoindevkit.NetworkKind
import org.bitcoindevkit.Persister
import org.bitcoindevkit.TxBuilder
import org.bitcoindevkit.Wallet
import org.bitcoindevkit.WordCount
import java.io.File

data class TxItem(val txid: String, val deltaSats: Long, val time: Long?, val confirmed: Boolean)

/**
 * Self-custody Bitcoin wallet. The keys live only on this phone.
 * TEST MODE: runs on Bitcoin signet (test coins with no value) until every legal check is done.
 */
class WalletManager(private val ctx: Context) {
    companion object {
        val NETWORK = Network.SIGNET
        const val ESPLORA = "https://mempool.space/signet/api"
        const val TEST_MODE = true
    }

    private val store = SecretStore(ctx)
    private val dbFile = File(ctx.filesDir, "wallet-signet.sqlite3")
    private var wallet: Wallet? = null
    private var persister: Persister? = null
    private val esplora by lazy { EsploraClient(ESPLORA) }
    private var scanned = false

    fun exists() = store.has()

    fun create(): String {
        val m = Mnemonic(WordCount.WORDS12)
        val words = m.toString()
        store.save(words)
        dbFile.delete()
        open()
        return words
    }

    fun restore(words: String) {
        Mnemonic.fromString(words.trim().lowercase().replace(Regex("\\s+"), " ")) // validates
        store.save(words.trim().lowercase().replace(Regex("\\s+"), " "))
        dbFile.delete()
        open()
    }

    fun words(): String? = store.load()

    @Synchronized
    fun open(): Wallet {
        wallet?.let { return it }
        val words = store.load() ?: error("No wallet yet")
        val key = DescriptorSecretKey(NetworkKind.TEST, Mnemonic.fromString(words), null)
        val ext = Descriptor.newBip84(key, KeychainKind.EXTERNAL, NetworkKind.TEST)
        val int = Descriptor.newBip84(key, KeychainKind.INTERNAL, NetworkKind.TEST)
        val existed = dbFile.exists()
        val p = Persister.newSqlite(dbFile.absolutePath)
        val w = if (existed) Wallet.load(ext, int, p, 25u) else Wallet(ext, int, NETWORK, p, 25u)
        w.persist(p)
        persister = p; wallet = w; scanned = existed
        return w
    }

    @Synchronized
    fun sync() {
        val w = open()
        val update = if (!scanned) esplora.fullScan(w.startFullScan().build(), 20uL, 4uL)
        else esplora.sync(w.startSyncWithRevealedSpks().build(), 4uL)
        w.applyUpdate(update)
        w.persist(persister!!)
        scanned = true
    }

    fun balanceSats(): Long = open().balance().total.toSat().toLong()

    @Synchronized
    fun newAddress(): String {
        val w = open()
        val a = w.revealNextAddress(KeychainKind.EXTERNAL).address.toString()
        w.persist(persister!!)
        return a
    }

    fun history(): List<TxItem> {
        val w = open()
        return w.transactions().mapNotNull { ct ->
            val txid = ct.transaction.computeTxid()
            val d = w.txDetails(txid) ?: return@mapNotNull null
            val (time, conf) = when (val pos = ct.chainPosition) {
                is ChainPosition.Confirmed -> pos.confirmationBlockTime.confirmationTime.toLong() to true
                is ChainPosition.Unconfirmed -> pos.timestamp?.toLong() to false
            }
            TxItem(txid.toString(), d.balanceDelta, time, conf)
        }.sortedByDescending { it.time ?: Long.MAX_VALUE }
    }

    /** Network fee in sats for a simple payment, using the fee rate we'll send with. */
    fun feeRateSatVb(): Long = runCatching {
        (esplora.getFeeEstimates()[3.toUShort()] ?: 2.0).toLong().coerceIn(1, 200)
    }.getOrDefault(2)

    @Synchronized
    fun send(address: String, sats: Long, satVb: Long): String {
        val w = open()
        val addr = Address(address, NETWORK)
        require(addr.isValidForNetwork(NETWORK)) { "That address isn’t a test-network address." }
        val psbt = TxBuilder()
            .addRecipient(addr.scriptPubkey(), Amount.fromSat(sats.toULong()))
            .feeRate(FeeRate.fromSatPerVb(satVb.toULong()))
            .finish(w)
        check(w.sign(psbt, null)) { "Couldn’t sign the payment." }
        val tx = psbt.extractTx()
        esplora.broadcast(tx)
        w.persist(persister!!)
        return tx.computeTxid().toString()
    }
}
