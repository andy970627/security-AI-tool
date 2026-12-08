#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""深度網路拆解 — 封包剖析練習產生器 / Packet-dissection lab generator.

這支程式會產生 pcaps/ 底下的練習檔（classic pcap，linktype=1 Ethernet）。
**這裡面寫死了每題的 flag ＝ 答案。練習時只看 pcaps/，別讀這支。**
全部內容都是自製的假流量，不含任何惡意程式或真實主機資料。

用法：
    python3 gen.py        # 產生 pcaps/net1.pcap net2.pcap net3.pcap

依賴：只用 Python 標準函式庫（struct / random），不需要 scapy。
刻意用手刻 header 的方式產生，和「自己寫 parser」是對稱的練習。
"""
import struct
import os
import random

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "pcaps")


# ---------------------------------------------------------------------------
# 低階：pcap 容器與各層 header 組裝（全部手刻，不靠 scapy）
# ---------------------------------------------------------------------------
PCAP_MAGIC = 0xA1B2C3D4  # 小端寫入時的 magic；代表後續欄位用小端

def pcap_global_header():
    # magic, ver_major, ver_minor, thiszone, sigfigs, snaplen, network(1=Ethernet)
    return struct.pack("<IHHiIII", PCAP_MAGIC, 2, 4, 0, 0, 65535, 1)

def pcap_record(ts_sec, ts_usec, data):
    # record header + 封包內容；incl_len == orig_len（沒有截斷）
    return struct.pack("<IIII", ts_sec, ts_usec, len(data), len(data)) + data

def cksum16(data):
    """16-bit 一補數和（IPv4 / TCP / UDP 共用）。"""
    if len(data) % 2:
        data += b"\x00"
    s = 0
    for i in range(0, len(data), 2):
        s += (data[i] << 8) | data[i + 1]
    s = (s >> 16) + (s & 0xFFFF)
    s += s >> 16
    return (~s) & 0xFFFF

def mac(s):
    return bytes(int(x, 16) for x in s.split(":"))

def ipv4(s):
    return bytes(int(x) for x in s.split("."))

def eth(dst, src, payload, ethertype=0x0800):
    return mac(dst) + mac(src) + struct.pack("!H", ethertype) + payload

def ip_hdr(src, dst, proto, payload, ident):
    ver_ihl = 0x45           # IPv4、IHL=5（20 bytes、無選項）
    total_len = 20 + len(payload)
    flags_frag = 0x4000      # Don't Fragment
    ttl = 64
    hdr = struct.pack("!BBHHHBBH4s4s",
                      ver_ihl, 0, total_len, ident, flags_frag,
                      ttl, proto, 0, ipv4(src), ipv4(dst))
    chk = cksum16(hdr)
    hdr = hdr[:10] + struct.pack("!H", chk) + hdr[12:]
    return hdr + payload

def tcp_seg(src_ip, dst_ip, sport, dport, seq, ack, flags, payload):
    data_off = (5 << 4)      # 20 bytes，無選項
    win = 64240
    hdr = struct.pack("!HHIIBBHHH", sport, dport, seq, ack,
                      data_off, flags, win, 0, 0)
    # TCP checksum：含 pseudo-header（來源/目的 IP、protocol、TCP 長度）
    pseudo = ipv4(src_ip) + ipv4(dst_ip) + struct.pack("!BBH", 0, 6, len(hdr) + len(payload))
    chk = cksum16(pseudo + hdr + payload)
    hdr = hdr[:16] + struct.pack("!H", chk) + hdr[18:]
    return hdr + payload

def udp_seg(src_ip, dst_ip, sport, dport, payload):
    length = 8 + len(payload)
    hdr = struct.pack("!HHHH", sport, dport, length, 0)
    pseudo = ipv4(src_ip) + ipv4(dst_ip) + struct.pack("!BBH", 0, 17, length)
    chk = cksum16(pseudo + hdr + payload) or 0xFFFF
    hdr = hdr[:6] + struct.pack("!H", chk) + hdr[8:]
    return hdr + payload


MAC_A = "02:00:00:00:00:01"
MAC_B = "02:00:00:00:00:02"


def write_pcap(name, records):
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, name), "wb") as f:
        f.write(pcap_global_header())
        for r in records:
            f.write(r)
    print(f"  wrote pcaps/{name} ({len(records)} packets)")


# ---------------------------------------------------------------------------
# net1 — 明文自訂協定，flag 跨多個封包、夾雜其他連線（練：過濾 + 依序重組）
# ---------------------------------------------------------------------------
def make_net1():
    FLAG = b"NETLAB{byte_level_tcp_reassembly}"
    client, server = "10.0.0.5", "10.0.0.9"
    cport, sport = 49000, 7777
    # flag 切三段，混在 DATA: 行裡，分散在三個 PSH 封包
    parts = [FLAG[0:12], FLAG[12:24], FLAG[24:]]
    recs = []
    ts = 1700000000
    ident = 1000
    seq_c = 1
    # 先來一段雜訊：另一條無關連線（不同埠）送一些誘餌
    for i, junk in enumerate([b"GET / HTTP/1.0\r\n", b"User-Agent: decoy\r\n", b"flag=not_here\r\n"]):
        seg = tcp_seg(client, server, 51000, 80, 1 + i * 20, 1, 0x18, junk)
        recs.append(pcap_record(ts, i * 1000, eth(MAC_B, MAC_A, ip_hdr(client, server, 6, seg, ident))))
        ident += 1
    # 真正的連線：HELLO 握手 + 三段 DATA
    lines = [b"HELLO lab-proto v1\n"]
    for p in parts:
        lines.append(b"DATA: " + p + b"\n")
    lines.append(b"BYE\n")
    for i, line in enumerate(lines):
        seg = tcp_seg(client, server, cport, sport, seq_c, 1, 0x18, line)
        recs.append(pcap_record(ts, 5000 + i * 1000,
                                eth(MAC_B, MAC_A, ip_hdr(client, server, 6, seg, ident))))
        seq_c += len(line)
        ident += 1
        # server 夾一個誘餌回應（不含 flag）
        rseg = tcp_seg(server, client, sport, cport, i + 1, seq_c, 0x10, b"")
        recs.append(pcap_record(ts, 5500 + i * 1000,
                                eth(MAC_A, MAC_B, ip_hdr(server, client, 6, rseg, ident))))
        ident += 1
    write_pcap("net1.pcap", recs)


# ---------------------------------------------------------------------------
# net2 — 自訂二進位 TLV 協定（UDP），flag 在某個 type（練：寫 TLV parser）
# 格式：type(u8) | length(u16 BE) | value[length]  連續排列
# ---------------------------------------------------------------------------
def make_net2():
    FLAG = b"NETLAB{tlv_parser_big_endian}"
    def tlv(t, v):
        return struct.pack("!BH", t, len(v)) + v
    body = b""
    body += tlv(0x01, b"sensor-07")          # NAME
    body += tlv(0x02, struct.pack("!I", 1700000000))  # TIME
    body += tlv(0x05, b"flag=decoy_wrong")   # 誘餌：看起來像但 type 不對
    body += tlv(0x07, FLAG)                  # FLAG（正解：type==0x07）
    body += tlv(0x02, struct.pack("!I", 1700000060))
    body += tlv(0xFF, b"END")
    client, server = "192.168.1.20", "192.168.1.1"
    seg = udp_seg(client, server, 40000, 9999, body)
    rec = pcap_record(1700000000, 0, eth(MAC_B, MAC_A, ip_hdr(client, server, 17, seg, 2000)))
    write_pcap("net2.pcap", [rec])


# ---------------------------------------------------------------------------
# net3 — TCP 亂序 + 單位元組 XOR（練：依 seq 重組 + 破 XOR）
# ---------------------------------------------------------------------------
def make_net3():
    FLAG = b"NETLAB{reorder_then_xor_0x5a}"
    KEY = 0x5A
    client, server = "172.16.5.2", "172.16.5.250"
    cport, sport = 55000, 1337
    # 把明文切成 5 段，逐段 XOR
    plain = b"BEGIN|" + FLAG + b"|END"
    size = (len(plain) + 4) // 5
    chunks = [plain[i:i + size] for i in range(0, len(plain), size)]
    base_seq = 10000
    segs = []
    seq = base_seq
    for c in chunks:
        enc = bytes(b ^ KEY for b in c)
        segs.append((seq, enc))
        seq += len(c)
    # 刻意打亂送出順序（亂序到達）
    order = list(range(len(segs)))
    random.Random(42).shuffle(order)
    recs = []
    ts = 1700000000
    ident = 3000
    for i, idx in enumerate(order):
        s, enc = segs[idx]
        seg = tcp_seg(client, server, cport, sport, s, 1, 0x18, enc)
        recs.append(pcap_record(ts, i * 1000,
                                eth(MAC_B, MAC_A, ip_hdr(client, server, 6, seg, ident))))
        ident += 1
    write_pcap("net3.pcap", recs)


if __name__ == "__main__":
    print("Generating packet-dissection labs into pcaps/ ...")
    make_net1()
    make_net2()
    make_net3()
    print("Done. 練習時只看 pcaps/，別讀這支產生器（它含答案）。")
