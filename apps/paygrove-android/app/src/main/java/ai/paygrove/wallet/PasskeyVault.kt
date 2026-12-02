package ai.paygrove.wallet

import android.app.Activity
import android.content.Context
import android.util.Base64
import androidx.credentials.CreatePublicKeyCredentialRequest
import androidx.credentials.CreatePublicKeyCredentialResponse
import androidx.credentials.CredentialManager
import androidx.credentials.GetCredentialRequest
import androidx.credentials.GetPublicKeyCredentialOption
import androidx.credentials.PublicKeyCredential
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.withContext
import org.json.JSONArray
import org.json.JSONObject
import java.net.HttpURLConnection
import java.net.URL
import java.security.MessageDigest
import java.security.SecureRandom
import javax.crypto.Cipher
import javax.crypto.Mac
import javax.crypto.spec.GCMParameterSpec
import javax.crypto.spec.SecretKeySpec

/**
 * Wallet backup locked by the person's passkey (face or fingerprint), kept on our servers.
 *
 * The passkey's PRF extension gives the phone a secret that only that passkey can produce. From it we derive
 * (1) an AES-256 key that encrypts the wallet words on the phone and (2) an access value the server checks
 * (it stores only a hash). The server keeps a locked box it cannot open. Passkeys sync through the person's
 * password manager, so on a new phone they sign in with the same passkey and the wallet comes back.
 */
class PasskeyVault(ctx: Context) {
    companion object {
        // Until paygrove.ai is ours, passkeys and the backup API live on the preview address.
        const val RP_ID = "paygrove.atom-domain-sites.pages.dev"
        const val API = "https://$RP_ID/api/vault/"
        private val PRF_INPUT = MessageDigest.getInstance("SHA-256").digest("paygrove-wallet-vault-v1".toByteArray())
    }

    class NoPasskey(msg: String) : Exception(msg)

    private val prefs = ctx.getSharedPreferences("paygrove_vault", Context.MODE_PRIVATE)
    private val cm = CredentialManager.create(ctx)
    private val rnd = SecureRandom()

    val backedUp: Boolean get() = prefs.getBoolean("backed_up", false)
    private var credId: String?
        get() = prefs.getString("cred", null)
        set(v) { prefs.edit().putString("cred", v).apply() }

    private fun b64u(b: ByteArray) = Base64.encodeToString(b, Base64.URL_SAFE or Base64.NO_WRAP or Base64.NO_PADDING)
    private fun unb64u(s: String) = Base64.decode(s, Base64.URL_SAFE or Base64.NO_WRAP or Base64.NO_PADDING)
    private fun random(n: Int) = ByteArray(n).also { rnd.nextBytes(it) }

    private fun hkdf(ikm: ByteArray, salt: ByteArray, info: String): ByteArray {
        val mac = Mac.getInstance("HmacSHA256")
        mac.init(SecretKeySpec(if (salt.isEmpty()) ByteArray(32) else salt, "HmacSHA256"))
        val prk = mac.doFinal(ikm)
        mac.init(SecretKeySpec(prk, "HmacSHA256"))
        return mac.doFinal(info.toByteArray() + byteArrayOf(1)) // one 32-byte block
    }

    private fun prfJson() = JSONObject().put("prf", JSONObject().put("eval", JSONObject().put("first", b64u(PRF_INPUT))))

    private fun prfFrom(responseJson: String): Pair<String, ByteArray?> {
        val o = JSONObject(responseJson)
        val first = o.optJSONObject("clientExtensionResults")?.optJSONObject("prf")?.optJSONObject("results")?.optString("first", "")
        return o.getString("id") to first?.takeIf { it.isNotEmpty() }?.let { unb64u(it) }
    }

    /** Makes a new passkey for this wallet and returns (credential id, PRF secret). */
    private suspend fun createPasskey(activity: Activity): Pair<String, ByteArray> {
        val req = JSONObject()
            .put("challenge", b64u(random(32)))
            .put("rp", JSONObject().put("id", RP_ID).put("name", "Paygrove"))
            .put("user", JSONObject().put("id", b64u(random(16))).put("name", "Paygrove wallet").put("displayName", "Paygrove wallet"))
            .put("pubKeyCredParams", JSONArray().put(JSONObject().put("type", "public-key").put("alg", -7)).put(JSONObject().put("type", "public-key").put("alg", -257)))
            .put("timeout", 120000)
            .put("attestation", "none")
            .put("authenticatorSelection", JSONObject().put("residentKey", "required").put("requireResidentKey", true).put("userVerification", "required"))
            .put("extensions", prfJson())
        val res = try {
            cm.createCredential(activity, CreatePublicKeyCredentialRequest(req.toString())) as CreatePublicKeyCredentialResponse
        } catch (e: Exception) {
            throw NoPasskey("Couldn’t make a passkey on this phone. ${e.message ?: ""}".trim())
        }
        val (id, prf) = prfFrom(res.registrationResponseJson)
        // Some password managers only hand out the PRF secret when signing in, so sign in once right away.
        return id to (prf ?: signIn(activity, id).second)
    }

    /** Signs in with a passkey (a specific one, or let the person pick) and returns (credential id, PRF secret). */
    private suspend fun signIn(activity: Activity, id: String?): Pair<String, ByteArray> {
        val req = JSONObject()
            .put("challenge", b64u(random(32)))
            .put("rpId", RP_ID)
            .put("timeout", 120000)
            .put("userVerification", "required")
            .put("extensions", prfJson())
        if (id != null) req.put("allowCredentials", JSONArray().put(JSONObject().put("type", "public-key").put("id", id)))
        val res = try {
            cm.getCredential(activity, GetCredentialRequest(listOf(GetPublicKeyCredentialOption(req.toString()))))
        } catch (e: Exception) {
            throw NoPasskey("Couldn’t sign in with your passkey. ${e.message ?: ""}".trim())
        }
        val cred = res.credential as? PublicKeyCredential ?: throw NoPasskey("That wasn’t a passkey.")
        val (cid, prf) = prfFrom(cred.authenticationResponseJson)
        return cid to (prf ?: throw NoPasskey("Your password manager can’t lock backups with passkeys yet. Update Google Play services and try again."))
    }

    private suspend fun post(path: String, body: JSONObject): JSONObject = withContext(Dispatchers.IO) {
        val c = URL(API + path).openConnection() as HttpURLConnection
        c.requestMethod = "POST"; c.doOutput = true; c.connectTimeout = 15000; c.readTimeout = 15000
        c.setRequestProperty("content-type", "application/json")
        c.outputStream.use { it.write(body.toString().toByteArray()) }
        val code = c.responseCode
        val text = (if (code < 400) c.inputStream else c.errorStream)?.bufferedReader()?.use { it.readText() } ?: "{}"
        val o = runCatching { JSONObject(text) }.getOrDefault(JSONObject())
        if (code >= 400) throw Exception(o.optString("error", "The backup service didn’t answer. Try again."))
        o
    }

    private fun auth(prf: ByteArray) = b64u(hkdf(prf, ByteArray(0), "paygrove-vault-auth"))

    /** Encrypts the wallet words with the passkey secret and stores the locked box with us. */
    private suspend fun upload(id: String, prf: ByteArray, words: String) {
        val salt = random(16)
        val key = SecretKeySpec(hkdf(prf, salt, "paygrove-vault-key"), "AES")
        val c = Cipher.getInstance("AES/GCM/NoPadding")
        val iv = random(12)
        c.init(Cipher.ENCRYPT_MODE, key, GCMParameterSpec(128, iv))
        c.updateAAD(id.toByteArray())
        val box = iv + c.doFinal(words.toByteArray(Charsets.UTF_8))
        post("save", JSONObject().put("cred", id).put("auth", auth(prf)).put("blob", b64u(box)).put("salt", b64u(salt)))
        credId = id
        prefs.edit().putBoolean("backed_up", true).apply()
    }

    /** New wallet: make a passkey, then back up the words with it. */
    suspend fun backUp(activity: Activity, words: String) {
        val existing = credId
        val (id, prf) = if (existing != null) signIn(activity, existing) else createPasskey(activity)
        upload(id, prf, words)
    }

    /** New phone: sign in with the passkey, fetch the locked box and open it. Returns the wallet words. */
    suspend fun restore(activity: Activity): String {
        val (id, prf) = signIn(activity, null)
        val o = post("get", JSONObject().put("cred", id).put("auth", auth(prf)))
        val box = unb64u(o.getString("blob"))
        val key = SecretKeySpec(hkdf(prf, unb64u(o.getString("salt")), "paygrove-vault-key"), "AES")
        val c = Cipher.getInstance("AES/GCM/NoPadding")
        c.init(Cipher.DECRYPT_MODE, key, GCMParameterSpec(128, box, 0, 12))
        c.updateAAD(id.toByteArray())
        val words = String(c.doFinal(box, 12, box.size - 12), Charsets.UTF_8)
        credId = id
        prefs.edit().putBoolean("backed_up", true).apply()
        return words
    }
}
