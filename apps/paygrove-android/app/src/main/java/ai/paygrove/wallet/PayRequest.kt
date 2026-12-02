package ai.paygrove.wallet

import android.net.Uri
import java.math.BigDecimal
import java.math.RoundingMode
import java.net.URLEncoder

/**
 * A payment request: who to pay, how much, and an optional rating link.
 * On the wire (NFC tap or QR) it is an https link, so phones without the app
 * (including iPhones) open https://paygrove.ai/pay and can still pay.
 * https://paygrove.ai/pay?u=<BIP21 bitcoin: URI>&r=<rating link>
 */
data class PayRequest(
    val address: String,
    val sats: Long?,
    val label: String?,
    val rateUrl: String?,
) {
    fun bip21(): String {
        val q = mutableListOf<String>()
        if (sats != null && sats > 0) q += "amount=" + BigDecimal(sats).movePointLeft(8).setScale(8, RoundingMode.DOWN).stripTrailingZeros().toPlainString()
        if (!label.isNullOrBlank()) q += "label=" + enc(label)
        return "bitcoin:$address" + if (q.isEmpty()) "" else "?" + q.joinToString("&")
    }

    fun tapUrl(): String {
        var u = "https://paygrove.ai/pay?u=" + enc(bip21())
        if (!rateUrl.isNullOrBlank()) u += "&r=" + enc(rateUrl)
        return u
    }

    companion object {
        private fun enc(s: String) = URLEncoder.encode(s, "UTF-8").replace("+", "%20")

        fun parse(text: String): PayRequest? {
            val t = text.trim()
            if (t.startsWith("https://paygrove.ai/pay", ignoreCase = true)) {
                val uri = Uri.parse(t)
                val inner = uri.getQueryParameter("u") ?: return null
                return parseBip21(inner)?.copy(rateUrl = uri.getQueryParameter("r"))
            }
            if (t.startsWith("bitcoin:", ignoreCase = true)) return parseBip21(t)
            if (t.matches(Regex("^(tb1|bc1|[mn2])[a-zA-Z0-9]{20,90}$"))) return PayRequest(t, null, null, null)
            return null
        }

        private fun parseBip21(s: String): PayRequest? {
            val body = s.substringAfter(':')
            val addr = body.substringBefore('?')
            if (addr.isBlank()) return null
            val params = if (body.contains('?')) body.substringAfter('?').split('&').mapNotNull {
                val k = it.substringBefore('='); val v = it.substringAfter('=', "")
                if (k.isBlank()) null else k.lowercase() to Uri.decode(v)
            }.toMap() else emptyMap()
            val sats = params["amount"]?.toBigDecimalOrNull()?.movePointRight(8)?.setScale(0, RoundingMode.DOWN)?.toLong()
            return PayRequest(addr, sats, params["label"], null)
        }
    }
}
