#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""net1 解答 — 手刻 parser 讀 pcap、過濾單一 TCP stream、依序重組。
教學重點：pcap 容器 → Ethernet → IPv4(IHL) → TCP(data offset) → payload。
用法：python3 solve1.py ../pcaps/net1.pcap
"""
import struct
import sys

def read_pcap(path):
    """回傳每個封包的原始 bytes（這裡 linktype=1，從 Ethernet 開始）。"""
    with open(path, "rb") as f:
        data = f.read()
    magic = struct.unpack("<I", data[:4])[0]
    assert magic == 0xA1B2C3D4, "非小端 classic pcap"
    off = 24  # 跳過 global header（24 bytes）
    pkts = []
    while off + 16 <= len(data):
        ts_sec, ts_usec, incl, orig = struct.unpack("<IIII", data[off:off + 16])
        off += 16
        pkts.append(data[off:off + incl])
        off += incl
    return pkts

def parse_eth(frame):
    ethertype = struct.unpack("!H", frame[12:14])[0]
    return ethertype, frame[14:]

def parse_ipv4(pkt):
    ver_ihl = pkt[0]
    ihl = (ver_ihl & 0x0F) * 4            # header 長度看低 4 bits
    proto = pkt[9]
    src = ".".join(str(b) for b in pkt[12:16])
    dst = ".".join(str(b) for b in pkt[16:20])
    total_len = struct.unpack("!H", pkt[2:4])[0]
    return proto, src, dst, pkt[ihl:total_len]

def parse_tcp(seg):
    sport, dport, seq, ack = struct.unpack("!HHII", seg[:12])
    data_off = (seg[12] >> 4) * 4          # data offset 在高 4 bits
    return sport, dport, seq, seg[data_off:]

def main(path):
    # 收集目標 stream（client 10.0.0.5:49000 → server 10.0.0.9:7777）的 payload
    stream = []
    for frame in read_pcap(path):
        ethertype, l3 = parse_eth(frame)
        if ethertype != 0x0800:
            continue
        proto, src, dst, l4 = parse_ipv4(l3)
        if proto != 6:
            continue
        sport, dport, seq, payload = parse_tcp(l4)
        if (src, sport, dst, dport) == ("10.0.0.5", 49000, "10.0.0.9", 7777) and payload:
            stream.append((seq, payload))
    stream.sort()                           # 依 seq 排序（本題已照序，養成習慣）
    blob = b"".join(p for _, p in stream)
    # 自訂協定：每行一個訊息，flag 在 "DATA: " 行
    flag = b""
    for line in blob.split(b"\n"):
        if line.startswith(b"DATA: "):
            flag += line[6:]
    print(flag.decode())

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "../pcaps/net1.pcap")
