#!/usr/bin/env python3
"""Check DEX integrity and correct stale signature/checksum before APK signing.

The input APK is a test build, not a reference APK. No reference binary or code
is copied into it. Only the standard DEX header integrity fields are rewritten.
APK v1 signatures are discarded because zipalign/apksigner will sign the result.
"""
import hashlib
import re
import struct
import sys
import zipfile
import zlib

source, output = sys.argv[1:]
count = 0
with zipfile.ZipFile(source) as src, zipfile.ZipFile(output, "w") as dst:
    for info in src.infolist():
        name = info.filename
        if re.fullmatch(r"META-INF/(?:MANIFEST\.MF|[^/]+\.(?:SF|RSA|DSA|EC))", name, re.I):
            continue
        data = src.read(info)
        if re.fullmatch(r"classes(?:[0-9]+)?\.dex", name):
            count += 1
            if len(data) < 112 or data[:4] != b"dex\n":
                raise ValueError(f"{name}: invalid DEX header")
            if struct.unpack_from("<I", data, 32)[0] != len(data):
                raise ValueError(f"{name}: invalid DEX file size")
            expected = hashlib.sha1(data[32:]).digest()
            checksum = zlib.adler32(data[12:]) & 0xFFFFFFFF
            if expected != data[12:32] or checksum != struct.unpack_from("<I", data, 8)[0]:
                fixed = bytearray(data)
                fixed[12:32] = expected
                struct.pack_into("<I", fixed, 8, zlib.adler32(fixed[12:]) & 0xFFFFFFFF)
                data = bytes(fixed)
                print(f"{name}: corrected DEX header integrity fields")
            else:
                print(f"{name}: DEX header already valid")
            assert hashlib.sha1(data[32:]).digest() == data[12:32]
            assert zlib.adler32(data[12:]) & 0xFFFFFFFF == struct.unpack_from("<I", data, 8)[0]
        dst.writestr(info, data)
if not count:
    raise ValueError("No DEX entries")
