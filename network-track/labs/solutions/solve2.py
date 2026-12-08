#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""net2 解答 — 抽出 UDP payload、手寫 TLV parser。
TLV 格式：type(u8) | length(u16 大端) | value[length]，連續排列。
flag 在 type==0x07 的那筆（別被 type 0x05 的誘餌騙了）。
用法：python3 solve2.py ../pcaps/net2.pcap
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

def udp_payload(frame):
    ihl = (frame[14] & 0x0F) * 4            # IPv4 header 長度
    l4 = frame[14 + ihl:]
    return l4[8:]                           # UDP header 固定 8 bytes

def parse_tlv(body):
    off = 0
    while off + 3 <= len(body):
        t = body[off]
        length = struct.unpack("!H", body[off + 1:off + 3])[0]   # 大端 u16
        value = body[off + 3:off + 3 + length]
        yield t, value
        off += 3 + length

def main(path):
    body = udp_payload(read_pcap(path)[0])
    for t, value in parse_tlv(body):
        if t == 0x07:
            print(value.decode())
            return
    print("未找到 FLAG TLV")

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "../pcaps/net2.pcap")
