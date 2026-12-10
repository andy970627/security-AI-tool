# 02 套娃圖片 / PNG Matryoshka

| 類別 | 難度 | 預估時間 | 對照 |
|---|---|---|---|
| Forensics（檔案結構、檔案雕刻） | L1 入門 | 15–30 分 | picoCTF「information」「Matryoshka doll」類題 |

> 僅限本機或實驗環境練習。

## 題目敘述（發給玩家）
這張圖看起來只是一張漸層色塊，但檔案大小好像比應該的大一點。flag 被拆成兩半藏在檔案裡。

## 發給玩家的檔案
- `dist/cover.png`

## 建題與驗證
```bash
python3 build.py && python3 solve.py
```

## 分層提示
1. 圖片除了像素，還有「中繼資料」。試試 `exiftool`、`strings`。
2. PNG 以 `IEND` 結尾。結尾之後還有東西嗎？`binwalk`、`xxd | tail`。
3. 看到 `PK` 開頭就是 ZIP，`unzip` 直接對整個檔案用也可以。

解法與出題說明見 [`SOLUTION.md`](SOLUTION.md)（有雷）。
