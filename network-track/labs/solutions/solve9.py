#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""net9 解答（防禦向）— 偵測 ARP 欺騙並看它造成的 MITM。
1) 掃 ARP reply，建 IP→{MAC}；某 IP 對應到兩個以上 MAC＝衝突（欺騙）。
2) gratuitous reply（sender_ip==target_ip）的那個 MAC＝攻擊者。
3) 找乙太目的地＝攻擊者 MAC 的明文封包（流量被導向他），讀出 flag。
用法：python3 solve9.py ../pcaps/net9.pcap
"""
import struct, sys, re

def read_pcap(path):
    data = open(path, "rb").read()
    off, out = 24, []
    while off + 16 <= len(data):
        incl = struct.unpack("<I", data[off + 8:off + 12])[0]
        off += 16; out.append(data[off:off + incl]); off += incl
    return out

def macs(b):
    return ":".join(f"{x:02x}" for x in b)

def main(path):
    frames = read_pcap(path)
    ip_to_macs, gratuitous = {}, {}
    for f in frames:
        if f[12:14] != b"\x08\x06":          # 只看 ARP
            continue
        arp = f[14:]
        op = struct.unpack("!H", arp[6:8])[0]
        sha, spa = macs(arp[8:14]), ".".join(str(x) for x in arp[14:18])
        tpa = ".".join(str(x) for x in arp[24:28])
        if op == 2:                           # reply
            ip_to_macs.setdefault(spa, set()).add(sha)
            if spa == tpa:                    # gratuitous：宣稱自己就是這個 IP
                gratuitous.setdefault(spa, set()).add(sha)
    spoofed = [ip for ip, s in ip_to_macs.items() if len(s) > 1]
    print("偵測到 ARP 衝突（欺騙）:", {ip: sorted(ip_to_macs[ip]) for ip in spoofed})
    attacker = sorted(gratuitous[spoofed[0]])[0]
    print("攻擊者 MAC:", attacker)
    for f in frames:
        if f[12:14] == b"\x08\x00" and macs(f[0:6]) == attacker:   # IPv4 導向攻擊者
            ihl = (f[14] & 0x0F) * 4
            payload = f[14 + ihl + ((f[14 + ihl + 12] >> 4) * 4):]
            m = re.search(rb"NETLAB\{[^}]*\}", payload)
            if m:
                print("被竊得的明文 flag:", m.group().decode())
                return

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "../pcaps/net9.pcap")
