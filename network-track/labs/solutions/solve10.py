#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""net10 解答（防禦向）— 手拆 TLS ClientHello，抽 SNI/套件，從廠商 extension 取 flag。
路徑：TCP payload = TLS record（type22|ver|len）→ handshake（type1|len3）→ body
（client_version|random32|session_id|cipher_suites|compression|extensions）→ 逐個 TLV extension。
用法：python3 solve10.py ../pcaps/net10.pcap
"""
import struct, sys

def read_pcap(path):
    data = open(path, "rb").read()
    off, out = 24, []
    while off + 16 <= len(data):
        incl = struct.unpack("<I", data[off + 8:off + 12])[0]
        off += 16; out.append(data[off:off + incl]); off += incl
    return out

def tcp_payload(frame):
    ihl = (frame[14] & 0x0F) * 4
    l4 = frame[14 + ihl:]
    return l4[(l4[12] >> 4) * 4:]

def be16(b, i):
    return struct.unpack("!H", b[i:i + 2])[0]

def main(path):
    rec = tcp_payload(read_pcap(path)[0])
    assert rec[0] == 0x16, "不是 TLS handshake record"
    hs = rec[5:5 + be16(rec, 3)]
    assert hs[0] == 0x01, "不是 ClientHello"
    body = hs[4:4 + int.from_bytes(hs[1:4], "big")]
    off = 2 + 32                               # client_version + random
    off += 1 + body[off]                       # session_id
    clen = be16(body, off); off += 2
    ciphers = [be16(body, off + i) for i in range(0, clen, 2)]; off += clen
    off += 1 + body[off]                       # compression
    ext_len = be16(body, off); off += 2
    end = off + ext_len
    sni, flag = None, None
    while off + 4 <= end:
        etype = be16(body, off); elen = be16(body, off + 2)
        data = body[off + 4:off + 4 + elen]; off += 4 + elen
        if etype == 0x0000:                    # SNI
            nlen = be16(data, 3)
            sni = data[5:5 + nlen].decode()
        elif etype == 0xFF01:                  # 廠商 extension
            flag = data.decode()
    print(f"SNI={sni}  cipher_suites={[hex(c) for c in ciphers]}")
    print(f"flag={flag}")

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "../pcaps/net10.pcap")
