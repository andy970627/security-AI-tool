#!/usr/bin/env python3
"""解題側：(1) 純手刻解析 pcap→抽 DNS qname→重組 flag；(2) 讀 PNG LSB→還原 flag。
不依賴 scapy/Wireshark，只用 struct/PIL/numpy。"""
import struct, numpy as np
from PIL import Image

def parse_pcap_dns(path):
    d=open(path,"rb").read()
    magic,=struct.unpack("<I",d[:4]); le="<" if magic==0xa1b2c3d4 else ">"
    off=24; chunks={}
    while off+16<=len(d):
        ts,tu,cap,orig=struct.unpack(le+"IIII",d[off:off+16]); off+=16
        pkt=d[off:off+cap]; off+=cap
        # Ethernet(14)+IP(20)+UDP(8) → DNS
        if len(pkt)<42 or pkt[12:14]!=b"\x08\x00": continue
        ihl=(pkt[14]&0x0f)*4; ipend=14+ihl
        if pkt[23]!=17: continue              # proto UDP
        dns=pkt[ipend+8:]
        # 跳過 12-byte DNS header，解 qname
        p=12; labels=[]
        while p<len(dns) and dns[p]!=0:
            l=dns[p]; labels.append(dns[p+1:p+1+l].decode()); p+=1+l
        qname=".".join(labels)             # e.g. 00-464c41477b...
        idx,_,data=qname.partition("-"); data=data.split(".")[0]
        chunks[int(idx)]=data
    hexstr="".join(chunks[i] for i in sorted(chunks))
    return bytes.fromhex(hexstr)

def extract_lsb(path):
    arr=np.array(Image.open(path).convert("RGB")).reshape(-1)
    bits=arr & 1
    by=np.packbits(bits[:(len(bits)//8)*8]).tobytes()
    return by.split(b"\x00")[0]

f1=parse_pcap_dns("exfil.pcap")
f2=extract_lsb("stego.png")
print("[1 DNS exfil] 重組 flag =", f1.decode(errors='replace'))
print("[2 LSB stego] 還原 flag =", f2.decode(errors='replace'))
import sys; sys.exit(0 if f1==f2==b"FLAG{f0r3ns1cs_dns_exf1l_plus_lsb_st3g0}" else 1)
