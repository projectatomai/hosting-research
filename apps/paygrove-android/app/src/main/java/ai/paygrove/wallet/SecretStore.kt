package ai.paygrove.wallet

import android.content.Context
import android.security.keystore.KeyGenParameterSpec
import android.security.keystore.KeyProperties
import android.util.Base64
import java.security.KeyStore
import javax.crypto.Cipher
import javax.crypto.KeyGenerator
import javax.crypto.SecretKey
import javax.crypto.spec.GCMParameterSpec

/** Keeps the wallet words on this phone, encrypted with a key that never leaves its secure hardware. The backup copy lives with us, locked by the passkey (see PasskeyVault). */
class SecretStore(ctx: Context) {
    private val prefs = ctx.getSharedPreferences("paygrove_secure", Context.MODE_PRIVATE)
    private val alias = "paygrove_wallet_key"

    private fun key(): SecretKey {
        val ks = KeyStore.getInstance("AndroidKeyStore").apply { load(null) }
        (ks.getEntry(alias, null) as? KeyStore.SecretKeyEntry)?.let { return it.secretKey }
        val gen = KeyGenerator.getInstance(KeyProperties.KEY_ALGORITHM_AES, "AndroidKeyStore")
        gen.init(
            KeyGenParameterSpec.Builder(alias, KeyProperties.PURPOSE_ENCRYPT or KeyProperties.PURPOSE_DECRYPT)
                .setBlockModes(KeyProperties.BLOCK_MODE_GCM)
                .setEncryptionPaddings(KeyProperties.ENCRYPTION_PADDING_NONE)
                .build()
        )
        return gen.generateKey()
    }

    fun has(): Boolean = prefs.contains("words")

    fun save(words: String) {
        val c = Cipher.getInstance("AES/GCM/NoPadding"); c.init(Cipher.ENCRYPT_MODE, key())
        val out = c.iv + c.doFinal(words.toByteArray(Charsets.UTF_8))
        prefs.edit().putString("words", Base64.encodeToString(out, Base64.NO_WRAP)).apply()
    }

    fun load(): String? {
        val b = prefs.getString("words", null)?.let { Base64.decode(it, Base64.NO_WRAP) } ?: return null
        val c = Cipher.getInstance("AES/GCM/NoPadding")
        c.init(Cipher.DECRYPT_MODE, key(), GCMParameterSpec(128, b, 0, 12))
        return String(c.doFinal(b, 12, b.size - 12), Charsets.UTF_8)
    }
}
