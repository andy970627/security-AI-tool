#!/usr/bin/env python3
"""出題者側：產生 (1) DNS 外洩 pcap（flag 以 hex 切塊藏在查詢子網域）純手刻 pcap；
(2) PNG LSB 隱寫藏 flag。僅供本機練習。"""
import struct, numpy as np
from PIL import Image
FLAG=b"FLAG{f0r3ns1cs_dns_exf1l_plus_lsb_st3g0}"

# ---- (1) DNS exfil pcap ----
def eth_ip_udp_dns(qname, txid):
    # DNS query
    def enc(name):
        out=b""
        for part in name.split("."): out+=bytes([len(part)])+part.encode()
        return out+b"\x00"
    dns=struct.pack(">HHHHHH", txid,0x0100,1,0,0,0)+enc(qname)+struct.pack(">HH",1,1)
    sport,dport=40000+ (txid%2000),53
    udp_len=8+len(dns)
    udp=struct.pack(">HHHH",sport,dport,udp_len,0)+dns
    src=bytes([10,0,0,5]); dst=bytes([10,0,0,53])
    total=20+len(udp)
    iph=struct.pack(">BBHHHBBH",0x45,0,total,txid,0,64,17,0)+src+dst
    # ip checksum
    s=sum(struct.unpack(">%dH"%(len(iph)//2),iph)); s=(s>>16)+(s&0xffff); s+=(s>>16)
    iph=iph[:10]+struct.pack(">H",(~s)&0xffff)+iph[12:]
    eth=b"\xde\xad\xbe\xef\x00\x53"+b"\xde\xad\xbe\xef\x00\x05"+b"\x08\x00"
    return eth+iph+udp
chunks=[FLAG.hex()[i:i+16] for i in range(0,len(FLAG.hex()),16)]
with open("exfil.pcap","wb") as f:
    f.write(struct.pack("<IHHiIII",0xa1b2c3d4,2,4,0,0,65535,1))  # global hdr, linktype=1 ETHERNET
    for i,ch in enumerate(chunks):
        pkt=eth_ip_udp_dns(f"{i:02d}-{ch}.exfil.evil.corp", 0x1000+i)
        f.write(struct.pack("<IIII", 1700000000+i,0, len(pkt),len(pkt))); f.write(pkt)
print("[gen] exfil.pcap:", len(chunks),"DNS 查詢")

# ---- (2) PNG LSB stego ----
rng=np.random.default_rng(42)
img=rng.integers(0,256,size=(64,64,3),dtype=np.uint8)
bits=np.unpackbits(np.frombuffer(FLAG+b"\x00", dtype=np.uint8))
flat=img.reshape(-1)
flat[:len(bits)]=(flat[:len(bits)]&0xFE)|bits
Image.fromarray(flat.reshape(64,64,3),"RGB").save("stego.png")
print("[gen] stego.png: LSB 藏", len(FLAG),"bytes")
