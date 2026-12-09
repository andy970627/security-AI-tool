# 歷屆最難題重解 × 競賽解題 SOP / Hardest CTF Problems & Solving SOP

> 鎖定各大賽（DEF CON Quals、Google CTF、Flare-On、PlaidCTF、HITCON 等）**公認最難**的題目，逐類別拆解其手法；能在本機／隔離環境重現的**實際跑過並驗證**，不能的則整理官方／高評價 writeup 的解法脈絡，誠實標註。配套一份深入的[競賽解題 SOP](#競賽解題-sop)。
>
> **合法前提**：所有利用手法僅限**自有或書面授權**的目標、CTF 官方靶機、或隔離實驗環境。見 [`../../DISCLAIMER.md`](../../DISCLAIMER.md)、[`../../compliance/taiwan-law.md`](../../compliance/taiwan-law.md)。

## 為什麼做這件事
重解名題不是為了炫技，而是把「最難的一線手法」變成自己肌肉記憶：看到題目能立刻對到打法、工具、卡關判斷。每類別挑的是**該類別的代表性天花板**，解法脈絡可遷移到同型新題。

## 重現狀態圖例 / Reproduction legend
| 標記 | 意思 |
|---|---|
| 🟢 **本機已重現** | 對照該手法做了等價重現題，在本容器實際跑過並驗證（見 [`repro/`](repro/)） |
| 🟡 **手法已復刻** | 核心運算在本機驗證，但非原賽題完整環境 |
| ⚪ **僅 writeup 脈絡** | 需原始附件或已下線服務，未在本機重現；整理官方／高評價解法 |

## 各類別頁
| 類別 | 代表最難題（來源） | 本頁 |
|---|---|---|
| **Pwn** | DEF CON Quals 堆利用、how2heap 技法庫 | [`pwn.md`](pwn.md) |
| **Reverse** | Flare-On 歷屆壓軸（自製 VM／混淆） | [`reverse.md`](reverse.md) |
| **Crypto** | Google CTF 2022 *Cycling*、ECDSA nonce 系列 | [`crypto.md`](crypto.md) |
| **Web** | PlaidCTF 2014 *bronies*、現代 SSRF/原型鏈 | [`web.md`](web.md) |
| **Forensics** | 記憶體／流量／隱寫綜合 | [`forensics.md`](forensics.md) |
| **Misc** | pyjail 沙箱逃逸（TSJ CTF 等） | [`misc.md`](misc.md) |

## 本機重現總表
8 題重現、最近一次 **PASS=8 / FAIL=0**。一鍵重跑與逐題對照見 [`repro/README.md`](repro/README.md)。

## 公開題檔哪裡找 / Where to get the originals
- [github.com/google/google-ctf](https://github.com/google/google-ctf)：Google CTF 歷屆題與官方解，附件齊全。
- [github.com/Nautilus-Institute/quals-2022](https://github.com/Nautilus-Institute/quals-2022) 與 [oooverflow.io](https://oooverflow.io/)：DEF CON Quals 主辦方題庫。
- [pwn.college/ctf-archive](https://pwn.college/ctf-archive/)：集結多場歷屆題、可直接開靶。
- [flare-on.com](https://flare-on.com/)：Flare-On 歷屆題與官方解答。
- [ctftime.org](https://ctftime.org/) 的 writeups：各題解題記錄與難度（解題隊數）索引。

## 競賽解題 SOP
完整流程（賽前→開賽→各類別打法→卡關判斷→團隊分工→賽後覆盤）見
[`../../sop/competition-solving-sop.md`](../../sop/competition-solving-sop.md)；
賽中節奏速查見 [`../../sop/ctf-playbook.md`](../../sop/ctf-playbook.md)。
