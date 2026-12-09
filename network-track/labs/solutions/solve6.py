#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""net6 解答 — 重建握手狀態機，依方向與訊息型別取出 flag。
逆推：訊息框架 type(1)|length(2 大端)|payload；用 IP 來源分方向（誰是 server）。
flag 只在 server 回應的 GRANT(0x13) 與 DATA(0x15)，依序串接；ERROR(0x1F) 是錯誤路徑的誘餌。
用法：python3 solve6.py ../pcaps/net6.pcap
"""
import struct, sys

SERVER_IP = "172.20.1.2"

def read_pcap(path):
    data = open(path, "rb").read()
    off, pkts = 24, []
    while off + 16 <= len(data):
        incl = struct.unpack("<I", data[off + 8:off + 12])[0]
        off += 16; pkts.append(data[off:off + incl]); off += incl
    return pkts

def parse(frame):
    ihl = (frame[14] & 0x0F) * 4
    l3 = frame[14:]
    src = ".".join(str(b) for b in l3[12:16])
    l4 = l3[ihl:]
    data_off = (l4[12] >> 4) * 4
    msg = l4[data_off:]
    mtype = msg[0]
    length = struct.unpack("!H", msg[1:3])[0]
    return src, mtype, msg[3:3 + length]

def main(path):
    flag = b""
    for f in read_pcap(path):
        src, mtype, payload = parse(f)
        if src == SERVER_IP and mtype in (0x13, 0x15):   # 只取 server 的 GRANT/DATA
            flag += payload
    print(flag.decode())

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "../pcaps/net6.pcap")
