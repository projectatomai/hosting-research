package ai.paygrove.wallet

import org.json.JSONObject
import java.net.HttpURLConnection
import java.net.URL

/** Bitcoin price in U.S. dollars, so everything can be shown in dollars first. */
object Price {
    @Volatile var usdPerBtc: Double = 0.0

    fun refresh(): Double {
        runCatching {
            val c = URL("https://mempool.space/api/v1/prices").openConnection() as HttpURLConnection
            c.connectTimeout = 8000; c.readTimeout = 8000
            c.inputStream.use { usdPerBtc = JSONObject(it.reader().readText()).getDouble("USD") }
        }
        return usdPerBtc
    }

    fun usd(sats: Long): String = if (usdPerBtc <= 0) "—" else money(sats / 1e8 * usdPerBtc)
    fun money(d: Double): String = "$" + String.format("%,.2f", d)
    fun satsFor(usd: Double): Long? = if (usdPerBtc <= 0) null else Math.round(usd / usdPerBtc * 1e8)
}
