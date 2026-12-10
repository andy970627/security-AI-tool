#!/usr/bin/env python3
"""出題側：編譯 vuln.c → dist/vuln，flag 寫進 dist/flag.txt（模擬遠端主機上的 flag 檔）。"""
import subprocess, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "lib"))
from forge import make_flag, dist_dir, write_answer

def main():
    flag = make_flag("overflowvar")
    here = Path(__file__).parent
    d = dist_dir(here)
    subprocess.run(["gcc", "-O0", "-fno-stack-protector", "-Wno-stringop-overflow", "-o", str(d / "vuln"), str(here / "vuln.c")], check=True)
    (d / "flag.txt").write_text(flag + "\n")
    write_answer(d, flag)

if __name__ == "__main__":
    main()
