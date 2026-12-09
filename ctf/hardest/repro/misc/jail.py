#!/usr/bin/env python3
"""pyjail 挑戰（模型對照：各賽 misc 常見 Python 沙箱逃逸）。
清空 __builtins__，封鎖 import/eval/exec/os/system/subprocess/open 等直接入口。
仍可藉物件圖 (type.__subclasses__) 取回真實 builtins 逃逸。僅限本機。"""
import sys
BLACK=["import","eval","exec","os","system","subprocess","open","popen","compile","\\x"]
def jail(code):
    low=code.lower()
    for b in BLACK:
        if b in low: return "封鎖字: "+b
    try:
        return repr(eval(code, {"__builtins__":{}}, {}))
    except Exception as e:
        return "Err: "+repr(e)
if __name__=="__main__":
    print(jail(sys.stdin.readline().rstrip("\n")))
