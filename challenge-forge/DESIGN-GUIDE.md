# 出題設計指南 / Challenge Design Guide

> 把 picoCTF、OverTheWire、PortSwigger Web Security Academy、弱點靶機／靶場、DVWA 的出題手法拆開來學，整理成一套能直接拿來出題的方法。本庫的自製題（[`challenges/`](challenges/)）就是照這份指南做的，每題的 `SOLUTION.md` 都有「出題設計說明」對照回這裡。
>
> 出題與架題僅限自有環境或已授權平台；題目服務預設只綁 `127.0.0.1`。見 [`../DISCLAIMER.md`](../DISCLAIMER.md)。

## 0. 三句話原則

1. **考技能，不考猜謎**：難度來自理解與技術，不是來自讀心或通靈（picoCTF：*Guessing should not be a part of the difficulty*）。
2. **先做出能解的原型，再調難度**：解題腳本先於題目包裝；沒有解題腳本的題目不准上線。
3. **每一個卡關點都要有回饋**：玩家做對一步要看得出來，做錯也要看得出「錯在哪一層」。

## 1. 出題流程（改寫自 picoCTF 官方出題文件）

| 步驟 | 做什麼 | 產出 |
|---|---|---|
| 1 構想 | 選一個「學起來有趣、實務上有用、或需要巧思」的資安概念；決定是**教學型**還是**新穎型** | 一句話考點 |
| 2 原型 | 最小可解版本：漏洞程式＋flag | `build.py`、漏洞程式 |
| 3 解題腳本 | 寫帶註解的 solve script，說明預期解法與要教的技能 | `solve.py`／`solve.sh` |
| 4 調難度 | 加減「旋鈕」（見第 3 節）；確認沒有非預期解 | 難度等級 |
| 5 包裝 | 題目敘述、主題故事、分層提示、發給玩家的檔案清單 | `README.md` |
| 6 測試 | 隨機 flag 跑多輪都能解；換人試玩；量時間 | `run_all.sh` 全綠 |
| 7 維運 | 監看解題率、修 bug、收集回饋 | 更新紀錄 |

出處：picoCTF 出題起手文件 [start-problem-dev](https://github.com/picoCTF/start-problem-dev) 與 [dev-advice.md](https://github.com/picoCTF/start-problem-dev/blob/master/dev-advice.md)；picoCTF 用 [cmgr](https://github.com/picoCTF/cmgr) 以 Docker 包題。

## 2. 難度分級（本庫 L1–L5 對照各平台）

| 本庫 | picoCTF | OverTheWire | PortSwigger WSA | DVWA | 靶機（VulnHub/HTB 慣例） | 特徵 |
|---|---|---|---|---|---|---|
| L1 入門 | 100 分 | Bandit 0–10 | Apprentice | Low | Very Easy | 一步、一個工具、提示直接 |
| L2 基礎 | 200 分 | Bandit 10–20、Natas 前段 | Apprentice→Practitioner | Medium | Easy | 兩三步、要懂原理才知道用哪個工具 |
| L3 進階 | 300 分 | Bandit 後段、Leviathan、Natas 中段 | Practitioner | High | Medium | 要繞過一層防禦或寫自動化 |
| L4 困難 | 400 分 | Narnia、Behemoth、Krypton 後段 | Expert | （超出） | Hard | 多個漏洞串連、需要客製 exploit |
| L5 專家 | 500 分 | Vortex、Utumno 等 | Expert 頂端 | （超出） | Insane | 新穎手法、研究等級，見 [`../ctf/README.md`](../ctf/README.md)（歷屆最難題重解在 PR #6 的 `ctf/hardest/`） |

picoCTF 的說法：**越偏教學越接近 100–200 分，越新穎越接近 400–500 分**；教學型題目應該在它的網頁版 webshell 裡就能解完。

## 3. 五個平台的出題手法拆解

### 3.1 picoCTF：教學優先的競賽題
- **每個實例的 flag 不同**：用模板產生每隊不同 flag，這是它主要的反作弊機制。靜態 flag 要明確標註。→ 本庫每題 `build.py` 都用 `make_flag()` 產生隨機 flag。
- **不要出現像答案的紅鯡魚**：長得像 flag 的假答案會造成大量客服回報。→ 本庫陷阱一律寫成一看就假的 `FORGE{not_this_one}`。
- **一定附解題腳本或走查**，並說明要教的技能。
- **可及性**：盡量用開源命令列工具能解；避免需要大量本機運算（玩家可能只有受限的網頁 shell）。
- **互動題的細節**：nc 互動腳本要設逾時、印完 flag 就結束；C 程式用 `scanf`/`fgets` 要處理 EOF；不要寫檔到磁碟；找不到 flag 檔只說「not found in the current directory」，不要叫人聯絡管理員。
- **Web 題**：不能讓人用路徑穿越直接讀 flag（除非那就是考點）；前端資源全部自帶；題目執行時不能連外網、不能依賴第三方 API。
- **可變狀態**（例如能被改的資料庫）要標示，改成每人一份實例。
- **Docker 基底映像用 SHA 固定**，避免日後漂移。

### 3.2 OverTheWire：階梯式 wargame
- **一關只教一個小技巧**，下一關的登入密碼就是這一關的答案 → 天然的進度鎖與成就感。
- **用 Linux 權限做隔離**：每關一個使用者，密碼檔只有該關使用者能讀；setuid 程式當作「升級到下一關」的媒介。
- **由易到難分成多個遊戲**：Bandit（Linux 基礎）→ Natas（Web）→ Leviathan／Narnia／Behemoth（二進位）→ Krypton（古典密碼）。
- 官網：[overthewire.org/wargames](https://overthewire.org/wargames/)。→ 本庫 [08 Shell 迷宮](challenges/08-shell-maze/README.md) 把 Bandit 1/2/3/5 的技巧收成一題三段。

### 3.3 PortSwigger Web Security Academy：一個 lab 一個漏洞
- **每個 lab 有明確可驗證的目標**（例如「以 administrator 登入」「刪掉使用者 carlos」），完成即自動判定，不用 flag 字串也能出題。
- **三個等級**：Apprentice／Practitioner／Expert；同一主題（如 SQLi）拆成一串 lab，從「判斷欄位數」到「盲注」逐步推進。
- **模擬真實應用**：購物站、部落格；漏洞放在真實功能裡，不是孤立的測試頁。
- **提供攻擊者工具**：需要攻擊者主機時給 exploit server，題目本身不必連外。
- 官網：[portswigger.net/web-security](https://portswigger.net/web-security)。→ 本庫 [10 弱金鑰 JWT](challenges/10-jwt-weak-secret/README.md) 照它的 JWT lab 設計，並刻意擋掉 `alg:none`，讓考點只剩一個。

### 3.4 弱點靶機／靶場（VulnHub、Hack The Box、TryHackMe、AD 靶場）
- **完整攻擊鏈**：偵查 → 立足點（foothold）→ 使用者 flag（`user.txt`）→ 提權 → root flag（`root.txt`）。兩個 flag 讓玩家知道自己走到哪。
- **漏洞來自真實錯誤設定**：預設密碼、過舊服務、可寫的 cron、sudo 規則、洩漏的備份檔，而不是刻意的謎題。
- **控制兔子洞**（rabbit hole）：可以有誘餌，但每條死路都要能在合理時間內被排除。
- **可重置**：靶機要能快照還原；多人共用的靶場要防止一人把環境弄壞。
- AD 靶場（如 GOAD）把多台主機、網域信任關係做成一張圖，考橫向移動。→ 本庫對應內容見 [`../red-team/active-directory.md`](../red-team/active-directory.md)；靶機型自製題排在第 2 批。

### 3.5 DVWA：同一個漏洞、四種安全等級
- **Low／Medium／High／Impossible**：難度不是換漏洞，而是一層一層加上「看似有效、其實有洞」的防禦；Impossible 示範正確修法。
- **View Source**：每個等級的原始碼都能看，玩家能對照「為什麼這層擋不住」。
- 原始碼：[digininja/DVWA](https://github.com/digininja/DVWA)（例如 `vulnerabilities/sqli/source/low.php … impossible.php`：Low 直接串接、Medium 用 `mysqli_real_escape_string` 但查詢在數字情境、Impossible 用 CSRF token＋`is_numeric`＋prepared statement）。
- → 本庫 [06 四段難度的 SQL 注入](challenges/06-sqli-levels/README.md) 照這個模式做。**這是設計教學型題組最值得學的一招。**

## 4. 難度旋鈕（同一題怎麼調難易）

| 旋鈕 | 變簡單 | 變難 |
|---|---|---|
| 資訊量 | 給原始碼、印出中間值 | 只給 binary、去符號、不回顯 |
| 步驟數 | 一步到位 | 多個漏洞串連 |
| 防禦層 | 無防禦 | 黑名單 → WAF → 正確但有邊界條件的防禦 |
| 自動化需求 | 手動可解 | 要寫腳本（盲注、爆破、大量互動） |
| 回饋 | 錯誤訊息詳細 | 只有成功／失敗、甚至只有時間差 |
| 熟悉度 | 經典手法 | 新組合、新協定、冷門格式（要給足說明） |

## 5. 各題型出題要點（整理自 PPP〈Suggestions for running a CTF〉與 picoCTF）

- **Web**：要大量請求或量時間的題目，要確定遠端也解得了，最好提供同網段的 shell；不能被路徑穿越秒解。
- **Pwn**：明確告知編譯保護（NX、PIE、canary、RELRO）與 libc 版本，或直接附上 libc；chroot 環境要有 `/bin/sh` 等基本程式，否則要寫在說明裡。
- **Reverse**：**確保只有一個輸入能通過檢查**，這是逆向題最常見的翻車；做不到就提供「任意通過的輸入都換成同一個 flag」的機制。惡意程式類題目要明講是惡意的。
- **Crypto**：讓人知道用的是什麼演算法（考破解，不考辨識）；短密文的古典密碼幾乎不可解，要給足長度。計算量控制在一般電腦一小時內。
- **Forensics**：帶玩家走一段調查故事，多個資料來源最後指向一個答案；網路題不要只考「Follow TCP Stream」；加密層不要多到把鑑識題變成密碼題；在乾淨沙箱裡製作，避免把自己的流量錄進去。
- **Misc**：避免純猜測、純爆破 zip 密碼、沒提示的隱寫、只要跑 metasploit／掃描器就能解的題、耗時的偵查題。

## 6. 公平性與品質驗收清單（本庫每題上架前逐項打勾）

- [ ] 一句話講得出考點；考點只有一個主軸（L4 以上可以串連，但每段都要能單獨說明）
- [ ] 有帶註解的解題腳本，且 `run_all.sh` 以隨機 flag 跑多輪全過
- [ ] 沒有「猜」的步驟；所有需要的資訊都在題目、附件或可推導的行為裡
- [ ] 唯一解（逆向、密碼題特別檢查）；假 flag 一看就假
- [ ] 不需要連外網、不依賴第三方服務；計算量在一般電腦數分鐘內
- [ ] 有可變狀態就隔離或唯讀；服務有逾時、處理 EOF、印完 flag 就結束
- [ ] 發給玩家的檔案清單明確；出題側檔案（原始碼、答案、伺服器機密）不會被發出或被網站讀到
- [ ] 題目敘述寫清楚 flag 格式；分層提示三層（方向 → 工具 → 幾乎答案）
- [ ] SOLUTION.md 有 SOP、出題設計說明、難度旋鈕、防禦對照
- [ ] 標註「僅限本機或實驗環境」

## 7. 壞題型（不要出）

| 壞題型 | 為什麼壞 | 改法 |
|---|---|---|
| 通靈題：自創編碼、藏在沒線索的位置 | 考運氣不考技能 | 用標準手法，或在題目給足線索 |
| 只能爆破的密碼（zip、隱寫工具密碼） | 比的是算力與字典 | 金鑰給在字典裡且字典附上（見 10 題）、或改考協定弱點 |
| 多解的 crackme | 玩家拿到「對」的輸入卻不是 flag | 逐字元比對＋長度檢查 |
| 依賴外部網站／API | 日後必壞 | 全部自帶 |
| 跑掃描器就解 | 不需要技能 | 掃描器只能找到入口，利用要靠理解 |
| 紅鯡魚 flag | 製造挫折與客服量 | 假答案明確寫 `not_this_one` |

## 8. 本庫的出題範本

每題一個資料夾，結構固定（範本見 [`TEMPLATE.md`](TEMPLATE.md)）：

```
NN-slug/
├── README.md     玩家看的：題目卡、敘述、發給玩家的檔案、分層提示
├── SOLUTION.md   有雷：解題 SOP ＋ 出題設計說明
├── build.py      出題側：產生 dist/（隨機 flag、題目檔、dist/.answer）
├── serve.py      （有服務的題目）只綁 127.0.0.1
├── solve.py / solve.sh  參考解，最後一行印出 flag
└── dist/         建題產物，不進 repo（.gitignore）
```

`run_all.sh N` 會把每題「建題 → 起服務 → 解題 → 比對答案」跑 N 輪，任何一輪失敗就算失敗。這一步真的抓到過問題：01 題原本的解法在「rot13 疊在 base32 外面」時會誤判，跑 10 輪才現形，改成回溯搜尋後 100 輪全過。

## 9. 倫理與法律
- 題目裡不放真實個資、真實憑證、未標示的真實惡意程式。
- 題目服務預設只綁本機；要開放給他人練習時放在隔離網段，並寫清楚使用規則。
- 從真實漏洞改編時，確認已公開修補，避免變成 0-day 散布；流程見 [`../compliance/responsible-disclosure.md`](../compliance/responsible-disclosure.md)。

## 參考來源（一手）
- picoCTF 出題文件：[start-problem-dev](https://github.com/picoCTF/start-problem-dev)、[dev-advice.md](https://github.com/picoCTF/start-problem-dev/blob/master/dev-advice.md)、[cmgr](https://github.com/picoCTF/cmgr)（2026-12-10 讀取）
- Plaid Parliament of Pwning：[Suggestions for running a CTF](https://github.com/pwning/docs/blob/master/suggestions-for-running-a-ctf.markdown)（2026-12-10 讀取）
- DVWA：[digininja/DVWA](https://github.com/digininja/DVWA)（2026-12-10 讀取 SQLi 各等級原始碼）
- Trail of Bits：[CTF Field Guide](https://trailofbits.github.io/ctf/)
- OverTheWire：[wargames](https://overthewire.org/wargames/)；PortSwigger：[Web Security Academy](https://portswigger.net/web-security)、[All labs](https://portswigger.net/web-security/all-labs)（等級與 lab 結構依官網公開描述整理；本次雲端環境無法連線再次確認內文，日後回本機時複查）
