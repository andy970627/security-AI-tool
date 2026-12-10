#!/usr/bin/env python3
"""解題側：看原始碼 → 追外部資源 → 查 robots.txt。用法：solve.py http://127.0.0.1:8003"""
import re, sys, urllib.request

def get(u):
    return urllib.request.urlopen(u, timeout=5).read().decode()

base = (sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8003").rstrip("/")
html = get(base + "/")
p1 = re.search(r"第 1 段 = (\S+)", html).group(1)
css_href = re.search(r'href="([^"]+\.css)"', html).group(1)
p2 = re.search(r"第 2 段 = (\S+)", get(f"{base}/{css_href}")).group(1)
hidden = re.search(r"Disallow: (\S+)", get(base + "/robots.txt")).group(1)
p3 = re.search(r"第 3 段 = ([^<\s]+)", get(base + hidden)).group(1)
print(p1 + p2 + p3)
