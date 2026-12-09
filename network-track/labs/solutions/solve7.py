#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""net7 解答（防禦向）— 從 pcap 掃出 NTLMSSP 訊息、解 SecurityBuffer 欄位。
每則訊息以 magic b"NTLMSSP\\x00" 開頭，+8 處是 message type（小端 u32）。
Type 3 的 UserName 欄位是一個 SecurityBuffer：固定 offset 36 放 len(u16)/maxlen(u16)/
buffer-offset(u32)，全部小端；字串是 UTF-16LE。flag 就在 UserName。
用法：python3 solve7.py ../pcaps/net7.pcap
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
    return l4[(l4[12] >> 4) * 4:]

def security_buffer(msg, field_off):
    length = struct.unpack("<H", msg[field_off:field_off + 2])[0]
    buf_off = struct.unpack("<I", msg[field_off + 4:field_off + 8])[0]
    return msg[buf_off:buf_off + length]

def main(path):
    for f in read_pcap(path):
        p = tcp_payload(f)
        i = p.find(b"NTLMSSP\x00")
        if i < 0:
            continue
        msg = p[i:]
        mtype = struct.unpack("<I", msg[8:12])[0]
        if mtype == 3:
            user = security_buffer(msg, 36)        # UserName 欄位固定在 offset 36
            print(user.decode("utf-16-le"))
            return
    print("未找到 Type 3 UserName")

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "../pcaps/net7.pcap")
