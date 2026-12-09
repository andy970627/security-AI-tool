#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""net4 解答 — 逆出未文件化二進位協定的框架，抽出帶 flag 的訊息型別。
觀察：每則訊息都以 magic b"RVP1" 開頭，接 type(1)|flags(1)|length(2 大端)|payload。
flag 在 type==0x03 的訊息（切成三段）。
用法：python3 solve4.py ../pcaps/net4.pcap
"""
import struct, sys

def read_pcap(path):
    data = open(path, "rb").read()
    off, pkts = 24, []
    while off + 16 <= len(data):
        incl = struct.unpack("<I", data[off + 8:off + 12])[0]
        off += 16; pkts.append(data[off:off + incl]); off += incl
    return pkts

def tcp_payload(frame):
    ihl = (frame[14] & 0x0F) * 4
    l4 = frame[14 + ihl:]
    data_off = (l4[12] >> 4) * 4
    return struct.unpack("!I", l4[4:8])[0], l4[data_off:]   # (seq, payload)

def walk_messages(blob):
    off = 0
    while off + 8 <= len(blob):
        assert blob[off:off + 4] == b"RVP1", "框架 magic 不符，欄位切錯了"
        mtype = blob[off + 4]
        length = struct.unpack("!H", blob[off + 6:off + 8])[0]   # 大端 length
        payload = blob[off + 8:off + 8 + length]
        yield mtype, payload
        off += 8 + length

def main(path):
    segs = sorted(tcp_payload(f) for f in read_pcap(path))      # 依 seq 重組 stream
    blob = b"".join(p for _, p in segs)
    flag = b"".join(p for t, p in walk_messages(blob) if t == 0x03)
    print(flag.decode())

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "../pcaps/net4.pcap")
