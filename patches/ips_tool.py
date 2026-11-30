#!/usr/bin/env python3
"""IPS patch applier for the Kingyo Chuuihou! (TC v1.5) Chinese patch.

Record layout (standard IPS):
    3 bytes offset (24-bit big-endian, absolute address in the target ROM)
    2 bytes length
    N bytes data
    length == 0 means an RLE record: 2 bytes count + 1 byte value
    file starts with "PATCH" and ends with "EOF"

IMPORTANT -- this patch does NOT apply to the 2 MB cartridge image as-is.
The translation adds ~1.2 MB of Chinese font tiles and helper code to banks
that a 2 MB cartridge does not have, so the ROM has to be expanded to 4 MB
(the added 2 MB are zero bytes) BEFORE the patch is applied:

    2 MB clean JP ROM  ->  + 2 MB of zeros  ->  4 MB  ->  IPS  ->  4 MB

That is exactly what this tool does, and it is why the result is
byte-identical to the ROM the patch author tested (SNES internal checksum
0x9CE1 / complement 0x631E).

No third-party dependencies -- python3 only.

Usage:
    python3 ips_tool.py apply <base.sfc> <patch.ips> <out.sfc>
    python3 ips_tool.py info  <patch.ips>
    python3 ips_tool.py verify <rom.sfc>
"""
import hashlib
import sys
import zlib

BASE_SIZE = 2097152
TARGET_SIZE = 4194304

# The clean Japanese cartridge image this patch was made against.
BASE_CRC32 = 0xC819109C
BASE_SHA256 = "3d216694c4752c8da6600c7a896b88881297c240815e7577b40d11779a16defc"

# The patched 4 MB image.
OUT_CRC32 = 0xBB4978AB
OUT_SHA256 = "3e4a7f97a9b3534913c6c88f4c1f6cac16bbb28f1934c6f5c589eccb2bfe6ecb"


def parse_ips(path):
    d = open(path, "rb").read()
    if d[:5] != b"PATCH":
        raise ValueError("not an IPS file: missing PATCH magic")
    recs = []
    i = 5
    while i < len(d):
        if d[i:i + 3] == b"EOF":
            break
        off = int.from_bytes(d[i:i + 3], "big")
        i += 3
        size = int.from_bytes(d[i:i + 2], "big")
        i += 2
        if size == 0:
            cnt = int.from_bytes(d[i:i + 2], "big")
            val = d[i + 2]
            i += 3
            data = bytes([val]) * cnt
        else:
            data = d[i:i + size]
            i += size
        recs.append((off, data))
    return recs


def snes_checksum(rom):
    """SNES cartridge checksum: the plain 16-bit sum of every byte in the
    image. The header stores it at $FFDE-$FFFF and its complement at
    $FFDC-$FFDD."""
    return sum(rom) & 0xFFFF


def apply(base, recs):
    if len(base) == BASE_SIZE:
        # Expand to 4 MB with zero bytes before patching.
        base = base + bytes(TARGET_SIZE - BASE_SIZE)
    elif len(base) < TARGET_SIZE:
        base = base + bytes(TARGET_SIZE - len(base))
    buf = bytearray(base)
    for off, data in recs:
        if off + len(data) > len(buf):
            buf.extend(b"\x00" * (off + len(data) - len(buf)))
        buf[off:off + len(data)] = data
    return bytes(buf)


def main():
    if len(sys.argv) < 3:
        print(__doc__)
        return 2
    cmd = sys.argv[1]
    if cmd == "info":
        recs = parse_ips(sys.argv[2])
        need = max(o + len(d) for o, d in recs)
        print("records      : %d" % len(recs))
        print("bytes written: %d" % sum(len(d) for _, d in recs))
        print("highest addr : 0x%06X" % need)
        print("base size    : >= %d bytes (%d KB)" % (need, need // 1024))
        return 0
    if cmd == "verify":
        rom = open(sys.argv[2], "rb").read()
        crc = zlib.crc32(rom) & 0xFFFFFFFF
        sha = hashlib.sha256(rom).hexdigest()
        print("size   : %d" % len(rom))
        print("crc32  : %08x" % crc)
        print("sha256 : %s" % sha)
        print("checksum: 0x%04X (complement 0x%04X)" %
              (snes_checksum(rom), (~snes_checksum(rom)) & 0xFFFF))
        ok = len(rom) == TARGET_SIZE and crc == OUT_CRC32 and sha == OUT_SHA256
        print("RESULT : %s" % ("OK - this is the TC v1.5 patched ROM"
                                if ok else "NOT the expected patched ROM"))
        return 0 if ok else 1
    if cmd == "apply":
        if len(sys.argv) != 5:
            print("usage: ips_tool.py apply <base.sfc> <patch.ips> <out.sfc>")
            return 2
        base_path, patch_path, out_path = sys.argv[2], sys.argv[3], sys.argv[4]
        base = open(base_path, "rb").read()
        crc = zlib.crc32(base) & 0xFFFFFFFF
        sha = hashlib.sha256(base).hexdigest()
        print("base   : %s" % base_path)
        print("size   : %d" % len(base))
        print("crc32  : %08x" % crc)
        if len(base) == BASE_SIZE and crc != BASE_CRC32:
            print("WARNING: this is a 2 MB image but its CRC32 is not "
                  "%08x (the clean Japanese cartridge)." % BASE_CRC32)
        recs = parse_ips(patch_path)
        print("patch  : %d records" % len(recs))
        out = apply(base, recs)
        open(out_path, "wb").write(out)
        ocrc = zlib.crc32(out) & 0xFFFFFFFF
        osha = hashlib.sha256(out).hexdigest()
        print("output : %s (%d bytes)" % (out_path, len(out)))
        print("crc32  : %08x" % ocrc)
        print("sha256 : %s" % osha)
        print("checksum: 0x%04X (complement 0x%04X)" %
              (snes_checksum(out), (~snes_checksum(out)) & 0xFFFF))
        if ocrc == OUT_CRC32 and osha == OUT_SHA256:
            print("RESULT : OK - byte-identical to the reference build")
            return 0
        print("RESULT : MISMATCH - the output is not the reference ROM.")
        print("         Check that the base ROM is the clean Japanese "
              "cartridge (CRC32 %08x)." % BASE_CRC32)
        return 1
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main())
