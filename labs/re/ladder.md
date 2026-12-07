# 🪜 逆向進階路線 / External Practice Ladder

> 自製題（[`README.md`](README.md)）練完後，往外部公開題庫走。各平台都是合法練習環境；**下載的題目檔一律在 VM 裡跑**。連結於 2026-12-07 以網路搜尋查證存在，平台內容會改版，以官網為準。

| 階段 | 去哪練 | 練什麼 | 過關標準 |
|---|---|---|---|
| 1 打底 | OpenSecurityTraining2：Architecture 1001 x86-64 Assembly（[課程介紹](https://www.classcentral.com/course/independent-architecture-1001-x86-64-assembly-66464)，免費） | x86-64 指令、呼叫慣例、堆疊 | 能手讀一個小函式的組語並說出功能 |
| 1 打底 | [Hackaday U：Introduction to Reverse Engineering with Ghidra](https://hackaday.io/course/172292-introduction-to-reverse-engineering-with-ghidra) | Ghidra 操作、重命名、型別 | 本庫 Level 1–3 不看提示解完 |
| 2 入門題 | picoCTF picoGym（[入門說明](https://picoctf.com/get_started.html)；練習區篩選 Reverse Engineering） | 大量入門到中階 Reverse 題 | 中階題能在 1 小時內解 |
| 2 入門題 | [crackmes.one](https://crackmes.one/) | 各語言、各難度 crackme | 難度 2–3 的題穩定解出 |
| 3 系統化 | [pwn.college Reverse Engineering 模組](https://pwn.college/archive/reverse-engineering/) | 循序漸進的 RE 關卡，含自製 VM 系列 | 完成整個模組 |
| 3 系統化 | [pwn.college Reversing Hell](https://pwn.college/dojo/reversing-hell) | 更難的逆向關卡 | 選做 |
| 4 實戰級 | [Flare-On 歷屆題](https://flare-on.com/)（Mandiant/Google FLARE 團隊年度賽） | Windows、.NET、混淆、真實惡意程式手法 | 每年前 5 題解出，對照官方解答 |
| 4 實戰級 | Flare-On 官方解答（例：[Flare-On 12 解答](https://security.googlecloudcommunity.com/community-blog-42/flare-on-12-challenge-solutions-6061)、[Flare-On 13 解答](https://security.googlecloudcommunity.com/community-blog-42/flare-on-13-challenge-solutions-8475)） | 學出題者的思路 | 解不出的題讀解答後重做 |
| 5 研究 | [`../../sop/vuln-discovery-from-re-sop.md`](../../sop/vuln-discovery-from-re-sop.md)＋[`../../references/re-papers.md`](../../references/re-papers.md) | 從逆向找真實漏洞、patch-diff | 在自己的實驗目標找出並寫 PoC |

## 搭配台灣賽事
AIS3、HITCON CTF、金盾獎的 Reverse 題型對照見 [`../../exams/knowledge-tool-map.md`](../../exams/knowledge-tool-map.md)。
