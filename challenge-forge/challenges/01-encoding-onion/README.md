# 01 編碼洋蔥 / Encoding Onion

| 類別 | 難度 | 預估時間 | 對照 |
|---|---|---|---|
| Misc（編碼辨識） | L1 入門 | 10–20 分 | picoCTF 100 分編碼題、CyberChef 練習 |

> 僅限本機或實驗環境練習。

## 題目敘述（發給玩家）
攔截到一段奇怪的字串 `onion.txt`。它被包了好幾層「編碼」（不是加密，沒有金鑰）。一層一層剝開，找到 `FORGE{...}`。

## 發給玩家的檔案
- `dist/onion.txt`

## 建題與驗證
```bash
python3 build.py        # 生成 dist/onion.txt（每次層數順序不同、flag 不同）
python3 solve.py        # 參考解
```

## 分層提示
1. 先看字元集：只有 0/1？只有 0-9a-f？全大寫加 2-7？有 `+/=`？
2. 每剝一層就再看一次字元集；CyberChef 的 Magic 功能可以幫你猜。
3. 解出亂碼不代表方向錯一定，可能是外層其實是 rot13（字元集和 base32 長得一樣），退回去換一種試。

解法與出題說明見 [`SOLUTION.md`](SOLUTION.md)（有雷）。
