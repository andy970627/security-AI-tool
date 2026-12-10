# 06 四段難度的 SQL 注入 / SQLi Levels

| 類別 | 難度 | 預估時間 | 對照 |
|---|---|---|---|
| Web（SQL injection） | L2 → L3（題內分 low/medium/high/impossible） | 30–60 分 | DVWA SQL Injection 四個安全等級、PortSwigger SQLi UNION 系列 |

> 僅限本機或實驗環境練習；服務只綁 127.0.0.1，資料庫唯讀。

## 題目敘述（發給玩家）
使用者查詢頁 `/?level=<等級>&id=<編號>` 會顯示名字。資料庫裡另有一張表藏著 flag。三個等級（low、medium、high）都打穿，同一個 flag 會出現三次；`impossible` 是正確修法，拿來對照，不用打。

- low：`/?level=low&id=1`
- medium：`/?level=medium&id=1`（開發者說「已經把單引號跳脫了」）
- high：`/?level=high`，id 改從 Cookie `id=` 讀（開發者說「還加了黑名單」）

## 啟動與驗證
```bash
python3 build.py
python3 serve.py 8006 &
python3 solve.py http://127.0.0.1:8006
```
本題服務原始碼 `serve.py` 可以給玩家看（DVWA 也提供 View Source），當作白箱練習。

## 分層提示
1. 先確定你的輸入落在 SQL 的「字串」還是「數字」位置。`id=1'` 和 `id=1 AND 1=2` 各有什麼反應？
2. UNION 要前後欄位數一樣（這裡是 2 欄）。資料表名稱可以從 `sqlite_master` 查。
3. high：黑名單只做「一次、分大小寫」的取代；查詢尾巴的 `LIMIT 1` 可以用註解吃掉；讓原本的查詢查不到東西，flag 才會是第一列。

解法與出題說明見 [`SOLUTION.md`](SOLUTION.md)（有雷）。
