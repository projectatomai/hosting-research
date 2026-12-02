package ai.paygrove.wallet

import android.nfc.cardemulation.HostApduService
import android.os.Bundle

/**
 * Makes this phone act like an NFC Forum Type 4 tag holding one NDEF URI record
 * (the payment request link). Another phone reading it gets the request.
 */
class NdefHceService : HostApduService() {
    companion object {
        @Volatile var ndefFile: ByteArray? = null

        fun setUrl(url: String?) {
            ndefFile = url?.let { buildNdefFile(it) }
        }

        private val SELECT_APP = hex("00A4040007D276000085010100")
        private val SELECT_APP_NO_LE = hex("00A4040007D2760000850101")
        private val SELECT_CC = hex("00A4000C02E103")
        private val SELECT_NDEF = hex("00A4000C02E104")
        private val OK = hex("9000")
        private val NOT_FOUND = hex("6A82")
        private val CC = hex("000F20003B00340406E1047FFF00FF")

        fun buildNdefFile(url: String): ByteArray {
            // URI record, https:// prefix code 0x04
            val rest = url.removePrefix("https://").toByteArray(Charsets.UTF_8)
            val payload = byteArrayOf(0x04) + rest
            val record = if (payload.size < 256) {
                byteArrayOf(0xD1.toByte(), 0x01, payload.size.toByte(), 'U'.code.toByte()) + payload
            } else {
                val n = payload.size
                byteArrayOf(0xC1.toByte(), 0x01, (n shr 24).toByte(), (n shr 16).toByte(), (n shr 8).toByte(), n.toByte(), 'U'.code.toByte()) + payload
            }
            return byteArrayOf((record.size shr 8).toByte(), record.size.toByte()) + record
        }

        fun hex(s: String) = ByteArray(s.length / 2) { s.substring(it * 2, it * 2 + 2).toInt(16).toByte() }
    }

    private var selected: ByteArray? = null

    override fun processCommandApdu(apdu: ByteArray, extras: Bundle?): ByteArray {
        val file = ndefFile ?: return NOT_FOUND
        return when {
            apdu.contentEquals(SELECT_APP) || apdu.contentEquals(SELECT_APP_NO_LE) -> { selected = null; OK }
            apdu.contentEquals(SELECT_CC) -> { selected = CC; OK }
            apdu.contentEquals(SELECT_NDEF) -> { selected = file; OK }
            apdu.size >= 5 && apdu[0] == 0x00.toByte() && apdu[1] == 0xB0.toByte() -> {
                val data = selected ?: return NOT_FOUND
                val offset = ((apdu[2].toInt() and 0xFF) shl 8) or (apdu[3].toInt() and 0xFF)
                var le = apdu[4].toInt() and 0xFF
                if (le == 0) le = 256
                if (offset >= data.size) return OK
                val end = minOf(data.size, offset + le)
                data.copyOfRange(offset, end) + OK
            }
            else -> NOT_FOUND
        }
    }

    override fun onDeactivated(reason: Int) { selected = null }
}
