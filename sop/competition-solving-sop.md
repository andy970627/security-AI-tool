# 競賽解題 SOP / Competition Solving SOP

> 一場 CTF 從報名到覆盤的完整作戰流程。比賽當下的速查節奏見 [`ctf-playbook.md`](ctf-playbook.md)；各類別最難題的手法拆解與本機重現見 [`../ctf/hardest/`](../ctf/hardest/)。
>
> **合法前提**：只打官方靶機／自有／書面授權目標。見 [`../DISCLAIMER.md`](../DISCLAIMER.md)、[`../compliance/taiwan-law.md`](../compliance/taiwan-law.md)。

## 0. 賽前準備 / Before（賽前一週 → 開賽前一小時）

### 環境與工具（前一週備妥，別開賽才裝）
- **基底 VM**：Kali/Parrot（隔離快照，見 [`../tools/virtualization.md`](../tools/virtualization.md)）。
- **各類別工具就定位**（開賽前開好、測過能跑）：
  - Pwn：`pwntools`、`gdb`+pwndbg、`one_gadget`、`ropper`、對應版本 glibc（`pwninit`/`patchelf`）。
  - Reverse：Ghidra、IDA/Binary Ninja、`radare2/rizin`、`z3`、`angr`、dnSpy/de4dot(.NET)。
  - Crypto：Sage、`pycryptodome`、`gmpy2`、`sympy`、`z3`、自備 LLL/Coppersmith 腳本。
  - Web：Burp Suite、`ffuf`/`feroxbuster`、`sqlmap`、瀏覽器 devtools、自架回連(ngrok/`nc`/interactsh)。
  - Forensics：Volatility3、Wireshark/tshark、`binwalk`/`foremost`、`zsteg`/`stegsolve`、Autopsy。
  - Misc：CyberChef(離線版)、pyjail 速查、`zbar`、音訊頻譜工具。
- **個人速查庫備手邊**：[PayloadsAllTheThings](https://github.com/swisskyrepo/PayloadsAllTheThings)、[HackTricks](https://book.hacktricks.xyz/)、[GTFOBins](https://gtfobins.github.io/)、自己的 writeup 筆記、[`../ctf/hardest/`](../ctf/hardest/) 的判題表與 [`repro/`](../ctf/hardest/repro/) 可直接改用的解題骨架。

### 情報（開賽前）
- 查主辦過往題風（ctftime 歷史、往年 writeup）：偏學術 crypto？偏 glibc pwn？Web 很硬？據此排人力。
- 看規則：**flag 格式**、計分（靜態/動態分數、首殺加成）、提示是否扣分、是否允許自動化/暴力、團隊人數、是否 attack-defense。
- 對時區、準備不中斷的網路與電力；長賽先排輪班。

## 1. 開賽分題 / Triage（前 30 分鐘最關鍵）
1. **掃一遍全部題**，建共用追蹤表：題名／類別／分數／狀態／負責人／卡點。
2. **先拿暖身分**：動態分數制下，低分題是「大家都會、拿來墊底」，先清；但別全隊擠暖身題。
3. **按專長派人**，一題一人為主、難題配對(pair)。
4. **一題一資料夾**：附件、筆記、嘗試紀錄分開，命名統一。
5. 標記「高價值高難度」題，安排最強戰力，但設**停損**（見 §3）。

## 2. 各類別解題流程 / Per-category（開場動作）
對照 [`../ctf/hardest/`](../ctf/hardest/) 各頁的「判題法」表快速定位手法。

- **Web** → [`web-attack-sop.md`](web-attack-sop.md)：先 recon（目錄/參數/技術棧）→ 找邏輯或解析缺陷 → 串鏈（SSRF/原型鏈/走私/注入）。回應封閉就上盲注([hardest/web](../ctf/hardest/web.md) 有可改用的二分盲注骨架)。
- **Pwn** → [`../ctf/pwn.md`](../ctf/pwn.md)：`checksec`+認 glibc → 找原語(溢位/UAF/fmt) → **先造 leak** → 升級任意寫 → 劫持控流。骨架見 [hardest/pwn](../ctf/hardest/pwn.md)（leak→ret2libc）。
- **Reverse** → [`reverse-engineering-sop.md`](reverse-engineering-sop.md)：triage → 找 main/dispatcher → 是 VM 就抽 opcode 表→模擬器/SMT；是變換就 z3 反解。骨架見 [hardest/reverse](../ctf/hardest/reverse.md)。
- **Crypto** → [`../ctf/crypto.md`](../ctf/crypto.md)：讀 source 找數學破綻 → 對 [hardest/crypto](../ctf/hardest/crypto.md) 判題表（小 e、nonce、部分位元、循環…）→ 套對應攻擊；格基題用現成 LLL 骨架。
- **Forensics** → [`forensics-extended.md`](forensics-extended.md) / [`packet-capture-sop.md`](packet-capture-sop.md)：先 `file`/`binwalk`/`follow stream` 粗篩 → 鎖定異常（隧道外洩、LSB、夾帶檔）→ 逐層解碼。
- **Misc**：看是 pyjail／編碼套娃／自訂機器，分別套 [hardest/misc](../ctf/hardest/misc.md) 的打法。

## 3. 卡關判斷 / When stuck（停損與換題）
- **20–30 分鐘無進展就換題**，把卡點、已試過什麼寫進追蹤表，別一題耗死。
- 卡關自問三件事：① 題目描述/檔名/分類的提示吃透了嗎？② 最簡單的假設試過了嗎（預設帳密、明顯字串、常見 payload）？③ 是不是少了一個原語（沒 leak、少一個 gadget、少一段資訊）？
- **回來看流程圖與判題表**，別亂換工具試。卡在環境（libc 版本、工具壞）先修環境。
- 難題「晾著發酵」：換人看、睡一下回頭看常有突破；臨賽末段回收所有卡關題再衝一輪。
- 自動化重複動作（pwntools/script），人只做判斷。

## 4. 團隊分工 / Team
- **依類別專長分流**，難題 pair；設一位 **協調者**維護追蹤表、避免兩人重工、決定何時增援。
- **共用筆記即時同步**（HackMD/共享 repo）：每題記進度、leak 到的位址、半成品腳本。
- Attack-Defense 另分守備（修補自己服務、佈署偵測）與攻擊（打別隊）兩組，見 [`../ctf/README.md`](../ctf/README.md) 的攻防賽制說明。
- 找到 flag **立刻交**並確認格式；交分後在追蹤表標完成。

## 5. 賽後覆盤 / After（最重要的學習）
每題寫 **writeup**（進步最快的環節）：
```markdown
## 題名（類別・分數・解題隊數）
- 來源：官方題檔/ctftime 連結
- 考點：這題在考什麼技術
- 過程：怎麼發現、怎麼解（關鍵指令/payload/腳本）
- 卡點：卡在哪、怎麼突破、花了多久
- 學到：下次遇到同型題的招式
- flag：FLAG{...}
```
- 沒解出的題：**讀官方/高評價 writeup 後重做一遍**，把手法補進個人速查與 [`../ctf/hardest/`](../ctf/hardest/) 對應判題表。
- 把可重用的解題骨架沉澱成腳本（參考 [`../ctf/hardest/repro/`](../ctf/hardest/repro/) 的 gen/solve 形式）。
- 團隊層級覆盤：哪類題吃虧→補訓練；分工/工具/環境哪裡卡→下次改。

## 深入 / Go deeper
- [CTF Field Guide](https://trailofbits.github.io/ctf/)、[CTFtime writeups](https://ctftime.org/writeups)
- 台灣賽事（AIS3、HITCON CTF、金盾獎）題型對照 [`../exams/knowledge-tool-map.md`](../exams/knowledge-tool-map.md)
- 練習階梯（RE）[`../labs/re/ladder.md`](../labs/re/ladder.md)
