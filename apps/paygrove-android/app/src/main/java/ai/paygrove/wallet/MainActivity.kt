package ai.paygrove.wallet

import android.content.Intent
import android.graphics.Bitmap
import android.net.Uri
import android.nfc.NfcAdapter
import android.os.Bundle
import androidx.activity.compose.setContent
import androidx.appcompat.app.AppCompatActivity
import androidx.biometric.BiometricManager
import androidx.biometric.BiometricManager.Authenticators.BIOMETRIC_WEAK
import androidx.biometric.BiometricManager.Authenticators.DEVICE_CREDENTIAL
import androidx.biometric.BiometricPrompt
import androidx.compose.foundation.Image
import androidx.compose.foundation.background
import androidx.compose.foundation.layout.*
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.text.KeyboardOptions
import androidx.compose.foundation.verticalScroll
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.asImageBitmap
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.input.KeyboardType
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import androidx.core.content.ContextCompat
import com.google.zxing.BarcodeFormat
import com.google.zxing.qrcode.QRCodeWriter
import com.journeyapps.barcodescanner.ScanContract
import com.journeyapps.barcodescanner.ScanOptions
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.delay
import kotlinx.coroutines.launch
import kotlinx.coroutines.withContext
import java.text.SimpleDateFormat
import java.util.Date
import java.util.Locale

private val Green = Color(0xFF0F3D2E)
private val Mint = Color(0xFF7FD1A3)
private val Gold = Color(0xFFE0A526)
private val Cream = Color(0xFFF6F8F5)

enum class Screen { Lock, Welcome, Restore, Home, Receive, Pay, Confirm, Done }

class MainActivity : AppCompatActivity() {
    private lateinit var wm: WalletManager
    private lateinit var vault: PasskeyVault
    private var backedUp by mutableStateOf(false)
    private var screen by mutableStateOf(Screen.Lock)
    private var incoming by mutableStateOf<PayRequest?>(null)
    private var nfcStatus by mutableStateOf("")
    private val scan = registerForActivityResult(ScanContract()) { r ->
        r.contents?.let { handleText(it) }
    }

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        wm = WalletManager(applicationContext)
        vault = PasskeyVault(applicationContext)
        backedUp = vault.backedUp
        handleIntent(intent)
        setContent { MaterialTheme(colorScheme = lightColorScheme(primary = Green, secondary = Mint, background = Cream, surface = Color.White)) { App() } }
        unlock()
    }

    override fun onNewIntent(intent: Intent) {
        super.onNewIntent(intent)
        handleIntent(intent)
    }

    private fun handleIntent(i: Intent?) {
        val data = i?.data?.toString() ?: return
        handleText(data)
    }

    private fun handleText(t: String) {
        val req = PayRequest.parse(t)
        if (req == null) { nfcStatus = "That isn’t a payment request."; return }
        incoming = req
        if (screen != Screen.Lock) screen = Screen.Confirm
    }

    // ---- Face or fingerprint ----
    private fun canAuth(): Boolean = BiometricManager.from(this).canAuthenticate(BIOMETRIC_WEAK or DEVICE_CREDENTIAL) == BiometricManager.BIOMETRIC_SUCCESS

    private fun authenticate(title: String, onOk: () -> Unit) {
        if (!canAuth()) { onOk(); return }
        val prompt = BiometricPrompt(this, ContextCompat.getMainExecutor(this), object : BiometricPrompt.AuthenticationCallback() {
            override fun onAuthenticationSucceeded(result: BiometricPrompt.AuthenticationResult) { onOk() }
        })
        prompt.authenticate(
            BiometricPrompt.PromptInfo.Builder().setTitle(title).setAllowedAuthenticators(BIOMETRIC_WEAK or DEVICE_CREDENTIAL).build()
        )
    }

    private fun unlock() {
        authenticate("Open Paygrove") {
            screen = when {
                !wm.exists() -> Screen.Welcome
                incoming != null -> Screen.Confirm
                else -> Screen.Home
            }
        }
    }

    // ---- NFC: read a request from another phone ----
    private fun startReading() {
        val nfc = NfcAdapter.getDefaultAdapter(this)
        if (nfc == null) { nfcStatus = "This phone has no NFC. Scan the QR code instead."; return }
        if (!nfc.isEnabled) { nfcStatus = "Turn on NFC in Settings, or scan the QR code."; return }
        nfcStatus = "Hold the back of your phone to the other phone."
        nfc.enableReaderMode(this, { tag ->
            val url = NfcReader.read(tag)
            runOnUiThread {
                if (url == null) nfcStatus = "Couldn’t read that. Try again, or scan the QR code."
                else { stopReading(); handleText(url) }
            }
        }, NfcAdapter.FLAG_READER_NFC_A or NfcAdapter.FLAG_READER_NFC_B or NfcAdapter.FLAG_READER_SKIP_NDEF_CHECK or NfcAdapter.FLAG_READER_NO_PLATFORM_SOUNDS, null)
    }

    private fun stopReading() { NfcAdapter.getDefaultAdapter(this)?.disableReaderMode(this) }

    override fun onPause() { super.onPause(); stopReading() }

    private fun scanQr() {
        scan.launch(ScanOptions().setPrompt("Scan a payment QR code").setBeepEnabled(false).setOrientationLocked(false).setDesiredBarcodeFormats(ScanOptions.QR_CODE))
    }

    // ---- UI ----
    @Composable
    fun App() {
        Surface(Modifier.fillMaxSize(), color = Cream) {
            Column(Modifier.fillMaxSize().systemBarsPadding()) {
                if (WalletManager.TEST_MODE && screen != Screen.Lock) {
                    Text("Test mode: test coins only, no real value", Modifier.fillMaxWidth().background(Color(0xFFFFF4DC)).padding(8.dp), color = Color(0xFF6B4A00), fontSize = 13.sp, textAlign = TextAlign.Center)
                }
                when (screen) {
                    Screen.Lock -> Center { Logo(); Spacer(Modifier.height(24.dp)); Pill("Unlock") { unlock() } }
                    Screen.Welcome -> Welcome()
                    Screen.Restore -> Restore()
                    Screen.Home -> Home()
                    Screen.Receive -> Receive()
                    Screen.Pay -> Pay()
                    Screen.Confirm -> Confirm()
                    Screen.Done -> Done()
                }
            }
        }
    }

    @Composable fun Center(content: @Composable ColumnScope.() -> Unit) =
        Column(Modifier.fillMaxSize().padding(24.dp), verticalArrangement = Arrangement.Center, horizontalAlignment = Alignment.CenterHorizontally, content = content)

    @Composable fun Page(content: @Composable ColumnScope.() -> Unit) =
        Column(Modifier.fillMaxSize().verticalScroll(rememberScrollState()).padding(20.dp), verticalArrangement = Arrangement.spacedBy(14.dp), content = content)

    @Composable fun Logo() {
        Box(Modifier.size(72.dp).background(Green, RoundedCornerShape(22.dp)), contentAlignment = Alignment.Center) { Text("🌱", fontSize = 34.sp) }
        Spacer(Modifier.height(10.dp)); Text("Paygrove", fontSize = 28.sp, fontWeight = FontWeight.ExtraBold, color = Green)
    }

    @Composable fun Pill(label: String, outlined: Boolean = false, enabled: Boolean = true, onClick: () -> Unit) {
        val m = Modifier.fillMaxWidth().heightIn(min = 54.dp)
        if (outlined) OutlinedButton(onClick, m, enabled = enabled, shape = RoundedCornerShape(999.dp)) { Text(label, fontSize = 17.sp, fontWeight = FontWeight.SemiBold) }
        else Button(onClick, m, enabled = enabled, shape = RoundedCornerShape(999.dp), colors = ButtonDefaults.buttonColors(containerColor = Green)) { Text(label, fontSize = 17.sp, fontWeight = FontWeight.SemiBold) }
    }

    @Composable fun Card(content: @Composable ColumnScope.() -> Unit) =
        Column(Modifier.fillMaxWidth().background(Color.White, RoundedCornerShape(22.dp)).padding(20.dp), verticalArrangement = Arrangement.spacedBy(6.dp), content = content)

    @Composable fun Back(to: Screen = Screen.Home) = TextButton({ stopReading(); NdefHceService.setUrl(null); screen = to }) { Text("‹ Back", color = Green, fontSize = 16.sp) }

    /** Locks the wallet backup with the passkey and stores it with us. Returns an error message, or null. */
    private suspend fun backUpNow(): String? {
        val words = withContext(Dispatchers.IO) { wm.words() } ?: return "No wallet yet."
        return runCatching { vault.backUp(this, words) }.fold({ backedUp = true; null }, { it.message ?: "Backup didn’t finish." })
    }

    @Composable
    fun Welcome() {
        val scope = rememberCoroutineScope()
        var busy by remember { mutableStateOf("") }
        var err by remember { mutableStateOf("") }
        Center {
            Logo(); Spacer(Modifier.height(8.dp))
            Text("Your own Bitcoin wallet. Pay anyone by tapping phones. Always shown in dollars.", textAlign = TextAlign.Center, color = Color(0xFF566A60))
            Spacer(Modifier.height(10.dp))
            Text("Your passkey (face or fingerprint) locks your wallet backup. No words to write down.", textAlign = TextAlign.Center, color = Color(0xFF566A60), fontSize = 14.sp)
            Spacer(Modifier.height(24.dp))
            if (err.isNotEmpty()) { Text(err, color = Color(0xFFB3261E), textAlign = TextAlign.Center); Spacer(Modifier.height(10.dp)) }
            Pill(if (busy == "create") "Creating…" else "Create my wallet", enabled = busy.isEmpty()) {
                busy = "create"; err = ""
                scope.launch {
                    withContext(Dispatchers.IO) { wm.create() }
                    backUpNow() // if the passkey step fails, the wallet still works and Home offers to try again
                    busy = ""; screen = Screen.Home
                }
            }
            Spacer(Modifier.height(10.dp))
            Pill(if (busy == "restore") "Getting your wallet…" else "I already have a wallet", outlined = true, enabled = busy.isEmpty()) {
                busy = "restore"; err = ""
                scope.launch {
                    val r = runCatching { val w = vault.restore(this@MainActivity); withContext(Dispatchers.IO) { wm.restore(w) } }
                    busy = ""
                    r.onSuccess { backedUp = true; screen = Screen.Home }.onFailure { err = it.message ?: "Couldn’t get your wallet back." }
                }
            }
            TextButton({ screen = Screen.Restore }) { Text("Moving from another wallet app?", color = Green, fontSize = 14.sp) }
        }
    }

    @Composable
    fun Restore() {
        var text by remember { mutableStateOf("") }
        var err by remember { mutableStateOf("") }
        val scope = rememberCoroutineScope()
        Page {
            Back(Screen.Welcome)
            Text("Bring a wallet from another app", fontSize = 24.sp, fontWeight = FontWeight.Bold)
            Text("Enter the 12 recovery words from your other wallet app. After this, your passkey keeps the backup, so you won’t need them again.", color = Color(0xFF566A60))
            OutlinedTextField(text, { text = it }, Modifier.fillMaxWidth().heightIn(min = 140.dp), placeholder = { Text("word word word …") })
            if (err.isNotEmpty()) Text(err, color = Color(0xFFB3261E))
            Pill("Restore wallet") {
                scope.launch {
                    val r = withContext(Dispatchers.IO) { runCatching { wm.restore(text) } }
                    if (r.isSuccess) { backUpNow(); screen = Screen.Home } else err = "Those words don’t look right. Check the spelling and order."
                }
            }
        }
    }

    @Composable
    fun Home() {
        var sats by remember { mutableStateOf<Long?>(null) }
        var txs by remember { mutableStateOf(listOf<TxItem>()) }
        var status by remember { mutableStateOf("Updating…") }
        var showBtc by remember { mutableStateOf(false) }
        var backingUp by remember { mutableStateOf(false) }
        var backupErr by remember { mutableStateOf("") }
        val scope = rememberCoroutineScope()
        fun refresh() = scope.launch {
            status = "Updating…"
            val r = withContext(Dispatchers.IO) { runCatching { Price.refresh(); wm.sync(); wm.balanceSats() to wm.history() } }
            r.onSuccess { sats = it.first; txs = it.second; status = "" }.onFailure { status = "Couldn’t reach the network. Pull to try again."; runCatching { sats = wm.balanceSats(); txs = wm.history() } }
        }
        LaunchedEffect(Unit) { refresh() }
        Page {
            Row(verticalAlignment = Alignment.CenterVertically) { Text("Paygrove", fontSize = 22.sp, fontWeight = FontWeight.ExtraBold, color = Green); Spacer(Modifier.weight(1f)); TextButton({ refresh() }) { Text("Refresh", color = Green) } }
            Card {
                Text("Your wallet", color = Color(0xFF566A60))
                Text(sats?.let { Price.usd(it) } ?: "—", fontSize = 44.sp, fontWeight = FontWeight.Bold)
                if (showBtc && sats != null) Text("${sats} sats · ${String.format("%.8f", sats!! / 1e8)} BTC" + if (Price.usdPerBtc > 0) " · ${Price.money(Price.usdPerBtc)} per BTC" else "", color = Color(0xFF566A60), fontSize = 14.sp)
                TextButton({ showBtc = !showBtc }, contentPadding = PaddingValues(0.dp)) { Text(if (showBtc) "Hide Bitcoin amounts" else "Show Bitcoin amounts", color = Green) }
                if (status.isNotEmpty()) Text(status, color = Color(0xFF566A60), fontSize = 14.sp)
            }
            if (!backedUp) Card {
                Text("Backup is off", fontWeight = FontWeight.Bold, color = Color(0xFF6B4A00))
                Text("Turn on backup so you can get this wallet back on a new phone. Your passkey locks it; we can’t open it.", color = Color(0xFF566A60), fontSize = 14.sp)
                if (backupErr.isNotEmpty()) Text(backupErr, color = Color(0xFFB3261E), fontSize = 13.sp)
                Pill(if (backingUp) "Turning on…" else "Turn on backup with passkey", enabled = !backingUp) {
                    backingUp = true
                    scope.launch { backupErr = backUpNow() ?: ""; backingUp = false }
                }
            } else Text("✓ Backed up, locked by your passkey", color = Green, fontSize = 14.sp, fontWeight = FontWeight.SemiBold)
            Row(horizontalArrangement = Arrangement.spacedBy(12.dp)) {
                Box(Modifier.weight(1f)) { Pill("Get paid") { screen = Screen.Receive } }
                Box(Modifier.weight(1f)) { Pill("Pay", outlined = true) { incoming = null; screen = Screen.Pay } }
            }
            Text("Activity", fontWeight = FontWeight.Bold, fontSize = 18.sp)
            if (txs.isEmpty()) Text("Nothing yet. To try it out, get free test coins from a signet faucet, then tap phones with a friend.", color = Color(0xFF566A60))
            txs.take(30).forEach { t ->
                Row(Modifier.fillMaxWidth().background(Color.White, RoundedCornerShape(16.dp)).padding(14.dp)) {
                    Column(Modifier.weight(1f)) {
                        Text(if (t.deltaSats >= 0) "Received" else "Sent", fontWeight = FontWeight.SemiBold)
                        Text((t.time?.let { SimpleDateFormat("MMM d, h:mm a", Locale.US).format(Date(it * 1000)) } ?: "Just now") + if (t.confirmed) "" else " · pending", color = Color(0xFF566A60), fontSize = 13.sp)
                    }
                    Text((if (t.deltaSats >= 0) "+" else "−") + Price.usd(kotlin.math.abs(t.deltaSats)), fontWeight = FontWeight.SemiBold)
                }
            }
            Pill("Get free test coins", outlined = true) { startActivity(Intent(Intent.ACTION_VIEW, Uri.parse("https://signetfaucet.com/"))) }
        }
    }

    @Composable
    fun Receive() {
        var usd by remember { mutableStateOf("") }
        var note by remember { mutableStateOf("") }
        var req by remember { mutableStateOf<PayRequest?>(null) }
        var paid by remember { mutableStateOf(false) }
        val scope = rememberCoroutineScope()
        val nfcOk = remember { NfcAdapter.getDefaultAdapter(this@MainActivity)?.isEnabled == true }
        DisposableEffect(Unit) { onDispose { NdefHceService.setUrl(null) } }
        LaunchedEffect(req) {
            val r = req ?: return@LaunchedEffect
            val start = withContext(Dispatchers.IO) { runCatching { wm.balanceSats() }.getOrDefault(0L) }
            while (!paid) {
                delay(6000)
                val now = withContext(Dispatchers.IO) { runCatching { wm.sync(); wm.balanceSats() }.getOrNull() }
                if (now != null && now > start) { paid = true; NdefHceService.setUrl(null) }
            }
        }
        Page {
            Back()
            Text("Get paid", fontSize = 26.sp, fontWeight = FontWeight.Bold)
            if (req == null) {
                OutlinedTextField(usd, { usd = it.filter { c -> c.isDigit() || c == '.' } }, Modifier.fillMaxWidth(), label = { Text("Amount in dollars (optional)") }, keyboardOptions = KeyboardOptions(keyboardType = KeyboardType.Decimal), singleLine = true)
                OutlinedTextField(note, { note = it.take(60) }, Modifier.fillMaxWidth(), label = { Text("What it’s for (optional)") }, singleLine = true)
                Pill("Ready to tap") {
                    scope.launch {
                        Price.usdPerBtc.takeIf { it > 0 } ?: withContext(Dispatchers.IO) { Price.refresh() }
                        val addr = withContext(Dispatchers.IO) { wm.newAddress() }
                        val sats = usd.toDoubleOrNull()?.let { Price.satsFor(it) }
                        val r = PayRequest(addr, sats, note.ifBlank { null }, null)
                        NdefHceService.setUrl(r.tapUrl()); req = r
                    }
                }
            } else {
                val r = req!!
                Card {
                    if (paid) {
                        Text("✓ Paid", fontSize = 30.sp, fontWeight = FontWeight.Bold, color = Green)
                        Text("The payment arrived in your wallet.")
                    } else {
                        Text(r.sats?.let { Price.usd(it) } ?: "Any amount", fontSize = 36.sp, fontWeight = FontWeight.Bold)
                        if (!r.label.isNullOrBlank()) Text(r.label, color = Color(0xFF566A60))
                        Text(if (nfcOk) "Ready. Ask them to hold their phone to the back of yours." else "NFC is off on this phone. They can scan this code instead.", color = Green, fontWeight = FontWeight.SemiBold)
                    }
                }
                if (!paid) {
                    val bmp = remember(r) { qr(r.tapUrl(), 720) }
                    Image(bmp.asImageBitmap(), "Payment QR code", Modifier.fillMaxWidth().aspectRatio(1f).background(Color.White, RoundedCornerShape(22.dp)).padding(16.dp))
                    Text("Works with any phone: tapping or scanning opens the payment, even without the app.", color = Color(0xFF566A60), fontSize = 14.sp)
                } else Pill("Done") { screen = Screen.Home }
            }
        }
    }

    @Composable
    fun Pay() {
        LaunchedEffect(Unit) { startReading() }
        DisposableEffect(Unit) { onDispose { stopReading() } }
        Page {
            Back()
            Text("Pay", fontSize = 26.sp, fontWeight = FontWeight.Bold)
            Card {
                Text("📲", fontSize = 48.sp)
                Text("Tap phones", fontSize = 22.sp, fontWeight = FontWeight.Bold)
                Text(nfcStatus.ifEmpty { "Hold the back of your phone to the other phone." }, color = Color(0xFF566A60))
            }
            Pill("Scan a QR code instead", outlined = true) { scanQr() }
        }
    }

    @Composable
    fun Confirm() {
        val r = incoming ?: run { screen = Screen.Home; return }
        var usd by remember { mutableStateOf(r.sats?.let { "%.2f".format(it / 1e8 * Price.usdPerBtc) } ?: "") }
        var fee by remember { mutableStateOf<Long?>(null) }
        var err by remember { mutableStateOf("") }
        var busy by remember { mutableStateOf(false) }
        val scope = rememberCoroutineScope()
        LaunchedEffect(Unit) {
            withContext(Dispatchers.IO) { if (Price.usdPerBtc <= 0) Price.refresh(); fee = wm.feeRateSatVb() }
            if (usd.isEmpty() && r.sats != null) usd = "%.2f".format(r.sats / 1e8 * Price.usdPerBtc)
        }
        val sats = r.sats ?: usd.toDoubleOrNull()?.let { Price.satsFor(it) }
        val feeSats = fee?.let { it * 141 }
        Page {
            Back()
            Text("Confirm payment", fontSize = 26.sp, fontWeight = FontWeight.Bold)
            Card {
                if (r.sats != null) Text(Price.usd(r.sats), fontSize = 40.sp, fontWeight = FontWeight.Bold)
                else OutlinedTextField(usd, { usd = it.filter { c -> c.isDigit() || c == '.' } }, Modifier.fillMaxWidth(), label = { Text("Amount in dollars") }, keyboardOptions = KeyboardOptions(keyboardType = KeyboardType.Decimal), singleLine = true)
                if (!r.label.isNullOrBlank()) Text("For: ${r.label}")
                Text("To ${r.address.take(10)}…${r.address.takeLast(6)}", color = Color(0xFF566A60), fontSize = 14.sp)
                if (feeSats != null) Text("Network fee about ${Price.usd(feeSats)}", color = Color(0xFF566A60), fontSize = 14.sp)
                if (sats != null) Text("$sats sats", color = Color(0xFF566A60), fontSize = 13.sp)
            }
            if (err.isNotEmpty()) Text(err, color = Color(0xFFB3261E))
            Pill(if (busy) "Sending…" else "Pay with face or fingerprint", enabled = !busy && sats != null && sats > 0) {
                authenticate("Confirm payment") {
                    busy = true; err = ""
                    scope.launch {
                        val res = withContext(Dispatchers.IO) { runCatching { wm.sync(); wm.send(r.address, sats!!, fee ?: 2) } }
                        busy = false
                        res.onSuccess { lastSent = Price.usd(sats!!); screen = Screen.Done }
                            .onFailure { err = it.message?.let { m -> if (m.contains("Insufficient", true)) "Not enough in your wallet for this payment and fee." else m } ?: "The payment didn’t go through." }
                    }
                }
            }
            Text("Bitcoin payments can’t be undone. Check the amount before you confirm.", color = Color(0xFF566A60), fontSize = 13.sp)
        }
    }

    private var lastSent by mutableStateOf("")

    @Composable
    fun Done() {
        val r = incoming
        Center {
            Box(Modifier.size(88.dp).background(Green, RoundedCornerShape(999.dp)), contentAlignment = Alignment.Center) { Text("✓", color = Color.White, fontSize = 44.sp) }
            Spacer(Modifier.height(14.dp))
            Text("Sent $lastSent", fontSize = 26.sp, fontWeight = FontWeight.Bold)
            Spacer(Modifier.height(20.dp))
            if (r?.rateUrl != null) {
                Text("How was your visit?", fontSize = 20.sp, fontWeight = FontWeight.SemiBold)
                Text("No tip. A great rating raises their bonus, and the company pays it.", color = Color(0xFF566A60), textAlign = TextAlign.Center)
                Spacer(Modifier.height(10.dp))
                Pill("Rate your visit") { startActivity(Intent(Intent.ACTION_VIEW, Uri.parse(r.rateUrl))) }
                Spacer(Modifier.height(10.dp))
            }
            Pill("Done", outlined = r?.rateUrl != null) { incoming = null; screen = Screen.Home }
        }
    }

    private fun qr(text: String, size: Int): Bitmap {
        val m = QRCodeWriter().encode(text, BarcodeFormat.QR_CODE, size, size)
        val px = IntArray(size * size) { i -> if (m[i % size, i / size]) 0xFF0F3D2E.toInt() else 0xFFFFFFFF.toInt() }
        return Bitmap.createBitmap(px, size, size, Bitmap.Config.ARGB_8888)
    }
}
