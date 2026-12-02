package ai.paygrove.wallet

import android.nfc.Tag
import android.nfc.tech.IsoDep
import android.nfc.tech.Ndef

/** Reads a payment request link from another phone (Type 4 tag emulation) or from an NFC sticker. */
object NfcReader {
    fun read(tag: Tag): String? {
        Ndef.get(tag)?.let { ndef ->
            try {
                ndef.connect()
                val msg = ndef.ndefMessage ?: ndef.cachedNdefMessage
                msg?.records?.forEach { r -> r.toUri()?.let { return it.toString() } }
            } catch (_: Exception) {
            } finally { runCatching { ndef.close() } }
        }
        val iso = IsoDep.get(tag) ?: return null
        return try {
            iso.connect(); iso.timeout = 3000
            if (!ok(iso.transceive(NdefHceService.hex("00A4040007D276000085010100")))) return null
            if (!ok(iso.transceive(NdefHceService.hex("00A4000C02E104")))) return null
            val head = iso.transceive(NdefHceService.hex("00B0000002"))
            if (!ok(head)) return null
            val len = ((head[0].toInt() and 0xFF) shl 8) or (head[1].toInt() and 0xFF)
            val out = java.io.ByteArrayOutputStream()
            var off = 2
            while (out.size() < len) {
                val n = minOf(0x3B, len - out.size())
                val r = iso.transceive(byteArrayOf(0x00, 0xB0.toByte(), (off shr 8).toByte(), off.toByte(), n.toByte()))
                if (!ok(r)) return null
                out.write(r, 0, r.size - 2); off += r.size - 2
                if (r.size <= 2) break
            }
            val rec = android.nfc.NdefMessage(out.toByteArray()).records.firstOrNull()
            rec?.toUri()?.toString()
        } catch (_: Exception) { null } finally { runCatching { iso.close() } }
    }

    private fun ok(r: ByteArray) = r.size >= 2 && r[r.size - 2] == 0x90.toByte() && r[r.size - 1] == 0x00.toByte()
}
