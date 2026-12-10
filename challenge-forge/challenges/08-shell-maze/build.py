#!/usr/bin/env python3
"""出題側（仿 OverTheWire Bandit 0–6 的「Linux 檔案操作」關卡）：在 dist/maze/ 生成迷宮，flag 拆 3 段：
  第 1 段：檔名就叫「-」的檔案（cat - 會變成讀 stdin）
  第 2 段：藏在隱藏資料夾裡、檔名有空白的檔案
  第 3 段：inhere/ 底下上百個檔案中，唯一「人類可讀 ＋ 剛好 1033 位元組 ＋ 不可執行」的那個
"""
import os, random, secrets, shutil, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "lib"))
from forge import make_flag, dist_dir, write_answer

SIZE = 1033

def main():
    flag = make_flag("shellmaze")
    n = len(flag)
    p1, p2, p3 = flag[: n // 3], flag[n // 3: 2 * n // 3], flag[2 * n // 3:]
    d = dist_dir(Path(__file__).parent)
    maze = d / "maze"
    shutil.rmtree(maze, ignore_errors=True)
    maze.mkdir()
    (maze / "-").write_text(f"part1={p1}\n下一段：這裡有東西藏起來了（ls 預設看不到）\n")
    hid = maze / ".backup"
    hid.mkdir()
    (hid / "notes for part two.txt").write_text(f"part2={p2}\n最後一段：inhere/ 裡 human-readable、{SIZE} bytes、不可執行的檔案\n")
    inhere = maze / "inhere"
    target = (random.randrange(20), random.randrange(10))
    for i in range(20):
        sub = inhere / f"maybehere{i:02d}"
        sub.mkdir(parents=True)
        for j in range(10):
            f = sub / f"-file{j}"
            if (i, j) == target:
                body = f"part3={p3}\n".encode()
                f.write_bytes(body + b" " * (SIZE - len(body) - 1) + b"\n")
                os.chmod(f, 0o640)
                continue
            kind = random.choice(["bin_same_size", "text_other_size", "text_same_size_exec"])
            if kind == "bin_same_size":           # 大小對，但不是文字（陷阱）
                f.write_bytes(os.urandom(SIZE))
            elif kind == "text_other_size":       # 文字，但大小不對
                f.write_text(("decoy " + secrets.token_hex(8) + "\n") * random.randint(1, 80))
            else:                                  # 文字、大小也對，但有執行權限（陷阱）
                body = f"part3=FORGE{{not_this_one}}\n".encode()
                f.write_bytes(body + b" " * (SIZE - len(body) - 1) + b"\n")
                os.chmod(f, 0o750)
                continue
            os.chmod(f, 0o640)
    write_answer(d, flag)

if __name__ == "__main__":
    main()
