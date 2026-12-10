# 🧪 出題工坊 / Challenge Forge

兩件事：**學怎麼出題**、**刷一套由淺到深的自製題**。每題都附解題 SOP 與出題設計說明，全部可在本機重現。

> 所有題目與攻擊步驟僅限本機或已授權的實驗環境。題目服務只綁 `127.0.0.1`。見 [`../DISCLAIMER.md`](../DISCLAIMER.md)。

## 先讀
- [`DESIGN-GUIDE.md`](DESIGN-GUIDE.md)：出題設計指南（出題流程、L1–L5 難度對照、picoCTF／OverTheWire／PortSwigger／靶機／DVWA 五種手法拆解、難度旋鈕、驗收清單、壞題型）
- [`TEMPLATE.md`](TEMPLATE.md)：出新題的範本

## 題目階梯

| # | 題目 | 類別 | 難度 | 考點 | 手法來源 |
|---|---|---|---|---|---|
| 01 | [編碼洋蔥](challenges/01-encoding-onion/README.md) | Misc | L1 | 從外觀辨識 base64/32、hex、binary、rot13，解錯會回溯 | picoCTF 編碼題 |
| 02 | [套娃圖片](challenges/02-png-matryoshka/README.md) | Forensics | L1 | PNG chunk 中繼資料、IEND 後黏 ZIP | picoCTF Forensics |
| 03 | [看原始碼](challenges/03-view-source/README.md) | Web | L1 | HTML/CSS 註解、robots.txt 洩漏路徑 | picoCTF Insp3ct0r |
| 08 | [Shell 迷宮](challenges/08-shell-maze/README.md) | General | L1 | 特殊檔名、隱藏檔、`find` 多條件 | OverTheWire Bandit |
| 04 | [XOR 密碼檢查器](challenges/04-xor-crackme/README.md) | Reverse | L2 | 反組譯找金鑰與密文、可逆運算 | picoCTF crackme |
| 05 | [已知明文](challenges/05-xor-known-plaintext/README.md) | Crypto | L2 | 重複金鑰 XOR＋已知 flag 開頭 | Cryptopals Set 1 |
| 07 | [蓋掉身分](challenges/07-overflow-variable/README.md) | Pwn | L2 | 棧溢位蓋相鄰變數、小端序 | picoCTF buffer overflow 0 |
| 06 | [四段難度的 SQL 注入](challenges/06-sqli-levels/README.md) | Web | L2→L3 | 字串／數字情境、黑名單繞過、Cookie 注入、參數化修法 | **DVWA 四等級**、PortSwigger SQLi |
| 09 | [小指數 RSA](challenges/09-rsa-small-e/README.md) | Crypto | L3 | e=3 無 padding、窮舉繞圈數 k | picoCTF miniRSA |
| 10 | [弱金鑰 JWT](challenges/10-jwt-weak-secret/README.md) | Web | L3 | HS256 離線爆破金鑰、偽造 admin | **PortSwigger JWT lab** |

建議順序就是表格由上往下。每題資料夾：`README.md`（題目，無雷）、`SOLUTION.md`（SOP＋出題設計，有雷）、`build.py`（建題）、`solve.py`／`solve.sh`（參考解）、有服務的題目另有 `serve.py`。

## 怎麼玩
```bash
cd challenges/06-sqli-levels
python3 build.py                 # 產生 dist/（每次 flag 不同）
python3 serve.py 8006 &          # 有 serve.py 的題目才要
# 自己解；卡住看 README 的分層提示；最後對照 SOLUTION.md
```
需求：Python 3.10+、gcc、binutils（objdump/nm）、bash。只用 Python 標準函式庫，不必另外裝套件。

## 一鍵驗證
```bash
./run_all.sh 10      # 每題建題→起服務→解題→比對答案，跑 10 輪（每輪 flag 與參數都隨機）
```
2026-12-10 結果：10 輪與 100 輪皆 **PASS=10 FAIL=0**。

## 路線圖
- [x] 第 1 批：出題設計指南＋範本＋L1–L3 共 10 題
- [ ] 第 2 批：L4–L5（格式化字串＋canary 繞過、ret2win/ROP、padding oracle、SSTI、布林／時間盲注、競態條件、自製 VM crackme、記憶體鑑識）＋一台「靶機型」多步驟題（foothold → user → root）
- [ ] picoGym 線上題逐題解題紀錄（雲端環境連不到 picoCTF，等使用者決定連線方式）
- 之後可參考：OverTheWire 其他 wargame、PortSwigger Web Security Academy 全系列
