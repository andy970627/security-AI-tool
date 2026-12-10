# 03 看原始碼 / View Source

| 類別 | 難度 | 預估時間 | 對照 |
|---|---|---|---|
| Web（資訊洩漏） | L1 入門 | 10–20 分 | picoCTF「Insp3ct0r」「where are the robots」、DVWA 前導 |

> 僅限本機或實驗環境練習；服務只綁 127.0.0.1。

## 題目敘述（發給玩家）
Forge 麵包店的網站看起來什麼都沒有。工程師上線前好像忘了清掉一些東西。flag 分成三段。

## 啟動與驗證
```bash
python3 build.py
python3 serve.py 8003 &          # 開 http://127.0.0.1:8003/
python3 solve.py http://127.0.0.1:8003
```

## 分層提示
1. 瀏覽器按 Ctrl+U（檢視原始碼），網頁畫面看不到的東西在這裡。
2. 網頁會載入其他檔案（CSS、JS），也看看它們的原始碼。
3. 搜尋引擎爬蟲會先讀哪個檔案？

解法與出題說明見 [`SOLUTION.md`](SOLUTION.md)（有雷）。
