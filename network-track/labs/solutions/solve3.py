#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""net3 解答 — TCP 亂序重組 + 破單位元組 XOR。
封包到達順序被打亂，必須依 TCP seq 排序才還原得出原始位元組串；
payload 全被同一個 byte XOR 過，用已知明文 "NETLAB{" 反推金鑰。
用法：python3 solve3.py ../pcaps/net3.pcap
"""
import struct
import sys

def read_pcap(path):
    with open(path, "rb") as f:
        data = f.read()
    off, pkts = 24, []
    while off + 16 <= len(data):
        incl = struct.unpack("<I", data[off + 8:off + 12])[0]
        off += 16
        pkts.append(data[off:off + incl])
        off += incl
    return pkts

def tcp_parts(frame):
    ihl = (frame[14] & 0x0F) * 4
    l4 = frame[14 + ihl:]
    seq = struct.unpack("!I", l4[4:8])[0]
    data_off = (l4[12] >> 4) * 4
    return seq, l4[data_off:]

def find_xor_key(cipher, crib=b"NETLAB{"):
    # 單位元組 XOR：只有 256 種金鑰，挑能讓已知明文出現的那個
    for k in range(256):
        plain = bytes(b ^ k for b in cipher)
        if crib in plain:
            return k, plain
    return None, None

def main(path):
    segs = [tcp_parts(f) for f in read_pcap(path)]
    segs = [(s, p) for s, p in segs if p]
    segs.sort(key=lambda x: x[0])          # 關鍵：依 seq 排序還原順序
    cipher = b"".join(p for _, p in segs)
    key, plain = find_xor_key(cipher)
    if key is None:
        print("找不到金鑰")
        return
    text = plain.decode(errors="replace")
    flag = text.split("|")[1] if "|" in text else text
    print(f"key=0x{key:02x}  flag={flag}")

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "../pcaps/net3.pcap")
