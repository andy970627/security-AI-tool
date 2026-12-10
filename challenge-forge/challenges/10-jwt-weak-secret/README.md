# 10 弱金鑰 JWT / JWT Weak Secret

| 類別 | 難度 | 預估時間 | 對照 |
|---|---|---|---|
| Web（認證、JWT） | L3 進階 | 30–60 分 | PortSwigger「JWT authentication bypass via weak signing key」 |

> 僅限本機或實驗環境練習；服務只綁 127.0.0.1。

## 題目敘述（發給玩家）
`/login` 會給你一張 guest 身分的 JWT（存在 Cookie `session`）。`/admin` 只歡迎 admin。開發者說簽章用 HS256，「改了就會被發現」。附上一份常見密碼字典 `wordlist.txt`。

## 啟動與驗證
```bash
python3 build.py
python3 serve.py 8010 &
python3 solve.py http://127.0.0.1:8010
```

## 分層提示
1. JWT 是 `header.payload.signature`，前兩段只是 base64url，誰都能讀（[jwt.io](https://jwt.io/)）。
2. 改 payload 會讓簽章不符。HS256 的簽章只依賴一把對稱金鑰：金鑰弱的話可以離線猜。
3. 用字典逐一算 `HMAC-SHA256(key, header.payload)`，和簽章比對；或用 `hashcat -m 16500`。

解法與出題說明見 [`SOLUTION.md`](SOLUTION.md)（有雷）。
