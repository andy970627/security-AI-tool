#!/usr/bin/env python3
"""出題側：flag 拆 3 段藏在「瀏覽器看不到、但原始碼看得到」的地方：
  1) index.html 的 HTML 註解  2) style.css 的 CSS 註解  3) robots.txt 指向的隱藏路徑
"""
import secrets, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "lib"))
from forge import make_flag, dist_dir, write_answer

def main():
    flag = make_flag("viewsource")
    n = len(flag)
    p1, p2, p3 = flag[: n // 3], flag[n // 3: 2 * n // 3], flag[2 * n // 3:]
    hidden = f"staff-only-{secrets.token_hex(3)}"
    site = dist_dir(Path(__file__).parent) / "site"
    (site / hidden).mkdir(parents=True, exist_ok=True)
    (site / "index.html").write_text(f"""<!doctype html>
<html><head><meta charset="utf-8"><title>Forge Bakery</title>
<link rel="stylesheet" href="style.css"></head>
<body><h1>歡迎光臨 Forge 麵包店</h1><p>今日特價：可頌。</p>
<!-- 開發備忘：flag 第 1 段 = {p1} ；第 2 段在樣式表 -->
</body></html>
""")
    (site / "style.css").write_text(f"body {{ font-family: sans-serif; }}\n/* 第 2 段 = {p2} ；第 3 段：機器人知道放哪 */\n")
    (site / "robots.txt").write_text(f"User-agent: *\nDisallow: /{hidden}/\n")
    (site / hidden / "index.html").write_text(f"<p>第 3 段 = {p3}</p>\n")
    write_answer(site.parent, flag)

if __name__ == "__main__":
    main()
