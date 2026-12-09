#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""net5 解答 — 辨出尾端校驗和、用它挑出真封包，再依 seq 重組。
逆推：每個 UDP datagram = seq(2 大端) | payload | checksum(1)，
其中 checksum == payload 位元組和的低 8 bits。校驗不過的是誘餌，丟掉。
用法：python3 solve5.py ../pcaps/net5.pcap
"""
import struct, sys

def read_pcap(path):
    data = open(path, "rb").read()
    off, pkts = 24, []
    while off + 16 <= len(data):
        incl = struct.unpack("<I", data[off + 8:off + 12])[0]
        off += 16; pkts.append(data[off:off + incl]); off += incl
    return pkts

def udp_payload(frame):
    ihl = (frame[14] & 0x0F) * 4
    return frame[14 + ihl + 8:]       # 跳過 IPv4(看 IHL) + UDP(8)

def main(path):
    valid = []
    for f in read_pcap(path):
        d = udp_payload(f)
        seq = struct.unpack("!H", d[:2])[0]
        payload, chk = d[2:-1], d[-1]
        if (sum(payload) & 0xFF) == chk:          # 只收校驗和對的
            valid.append((seq, payload))
    valid.sort()                                  # 依 seq 排序
    print(b"".join(p for _, p in valid).decode())

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "../pcaps/net5.pcap")
