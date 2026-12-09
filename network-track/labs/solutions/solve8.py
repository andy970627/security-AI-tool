#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""net8 解答（防禦向）— 在雜訊連線中找週期性 beacon。
對每個 (src,dst) 分組，算連線時間的間隔序列；變異係數（stddev/mean）最小＝最規律＝C2。
用時間型態找 C2，加密也成立。找到後依時間重組該組 payload 取 flag。
用法：python3 solve8.py ../pcaps/net8.pcap
"""
import struct, sys

def read_pcap(path):
    data = open(path, "rb").read()
    off, out = 24, []
    while off + 16 <= len(data):
        ts = struct.unpack("<I", data[off:off + 4])[0]
        incl = struct.unpack("<I", data[off + 8:off + 12])[0]
        off += 16; out.append((ts, data[off:off + incl])); off += incl
    return out

def parse(frame):
    ihl = (frame[14] & 0x0F) * 4
    l3 = frame[14:]
    src = ".".join(str(b) for b in l3[12:16])
    dst = ".".join(str(b) for b in l3[16:20])
    l4 = l3[ihl:]
    payload = l4[(l4[12] >> 4) * 4:]
    return src, dst, payload

def cv(times):
    times = sorted(times)
    gaps = [times[i + 1] - times[i] for i in range(len(times) - 1)]
    mean = sum(gaps) / len(gaps)
    if mean == 0:
        return 0.0
    var = sum((g - mean) ** 2 for g in gaps) / len(gaps)
    return (var ** 0.5) / mean

def main(path):
    groups = {}
    for ts, frame in read_pcap(path):
        src, dst, payload = parse(frame)
        groups.setdefault((src, dst), []).append((ts, payload))
    best, best_cv = None, None
    for key, lst in groups.items():
        if len(lst) < 4:                 # beacon 需要夠多次才看得出週期
            continue
        c = cv([t for t, _ in lst])
        if best_cv is None or c < best_cv:
            best, best_cv = key, c
    lst = sorted(groups[best])
    flag = b"".join(p for _, p in lst)
    print(f"beacon={best[0]}->{best[1]}  變異係數={best_cv:.3f}  flag={flag.decode()}")

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "../pcaps/net8.pcap")
