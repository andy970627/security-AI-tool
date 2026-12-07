# SOP：從逆向找漏洞 / Vulnerability Discovery from RE

> **這是整個逆向區的 capstone——「對各種 app 找到可分析的漏洞點」的可重複流程。** 僅限自有、CTF 靶或**書面授權**的目標；野外發現漏洞一律走 [`../compliance/responsible-disclosure.md`](../compliance/responsible-disclosure.md)（TWCERT/CC），不自行擴大驗證。見 [`../DISCLAIMER.md`](../DISCLAIMER.md)。
>
> 底層基礎見 [`../tools/re-foundations.md`](../tools/re-foundations.md)；技術細節見 [`program-analysis-techniques.md`](program-analysis-techniques.md)；論文依據見 [`../references/re-papers.md`](../references/re-papers.md)。各平台取得與載入流程見 [`android-re-sop.md`](android-re-sop.md)、[`ios-re-sop.md`](ios-re-sop.md)、[`firmware-re-sop.md`](firmware-re-sop.md)。

## 心法 / Mindset
漏洞＝**攻擊者可控的輸入**沿著資料流抵達一個**危險操作**，且**可達、無足夠檢查**。流程就是把這句話拆成五步，逐步縮小到一個可重現的點。

## 五步管線 / The pipeline

```
① 列舉攻擊面  → ② 辨識危險 sink → ③ 追輸入到 sink
            → ④ 確認可達性    → ⑤ 實驗室 PoC → 揭露/報告
```

### ① 列舉攻擊面 / Attack surface
找「外界資料從哪裡進來」：
- 網路監聽（socket、RPC、HTTP handler）
- 檔案/格式解析器（parser：影像、文件、封包、設定）
- IPC / 驅動 IOCTL / 共享記憶體
- 環境變數、命令列 argv、環境假設
- 匯出 API / 外掛介面 / 反序列化入口

工具：Ghidra/IDA 看匯入與匯出、字串、交叉參照；`nm`/`readelf`/`objdump`；動態用 Frida 列出被呼叫的函式。

### ② 辨識危險 sink / Dangerous sinks
| 類別 | 常見 sink | 風險 |
|---|---|---|
| 記憶體拷貝 | `memcpy` `strcpy` `strcat` `sprintf` `gets` | 緩衝區溢位 |
| 格式字串 | `printf(user)` `syslog(user)` | 格式字串漏洞 |
| 大小運算 | `malloc(a*b)` `len-1` 無號下溢 | 整數溢位→堆積溢位 |
| 命令/路徑 | `system` `exec*` `popen` | 命令注入 |
| 反序列化 | `unserialize`/自製解析 | 型別混淆、任意物件 |
| 釋放/使用 | `free` 後再用、重複 free | UAF / double-free |

在反編譯器裡對這些符號做 xref，列出每個呼叫點。

### ③ 追輸入到 sink / Trace input → sink
- **靜態污點/資料流**：從攻擊面入口往下，追哪個引數可被外界影響到。Ghidra 11.4 的反編譯器支援污點引擎（搭配 CTADL、AngryGhidra）。
- 看 sink 的長度/大小引數是否來自可控輸入、中途有沒有邊界檢查（注意被最佳化掉的檢查）。
- 技術選型見 [`program-analysis-techniques.md`](program-analysis-techniques.md)。

### ④ 確認可達性 / Reachability
證明「那條路真的走得到」：
- **符號執行**（angr）：求出能抵達 sink、繞過沿途檢查的輸入。
- **覆蓋導向 fuzzing**（AFL++/LibAFL）：對 parser 類最有效，讓它自己撞出 crash。
- **定向 fuzzing**（AFLGo）：已知可疑位置（如 patch 點）時導向該處。
- 二進位相似度/patch-diff（BinDiff/Diaphora）：比對修補前後找「被悄悄修掉的 bug」（n-day）。

### ⑤ 實驗室 PoC 與揭露 / Lab PoC & disclosure
- 在**隔離實驗室**做到「可重現的 crash → 釐清可控程度」，記錄輸入、崩潰點、暫存器/記憶體狀態、可利用性初判（控流劫持？資料導向？）。
- **止於概念驗證**：本庫到「找到並證明漏洞點＋可重現 PoC」為止，不提供針對真實第三方軟體的即用武器化。利用技術的學習走 CTF/pwn（[`../ctf/pwn.md`](../ctf/pwn.md)）與授權實驗室。
- 若目標是他人系統：**停**，走負責任揭露（TWCERT/CC 或廠商管道），附最小重現資訊。

## 各目標類型怎麼接 / By target
| 目標 | 取得/載入 | 之後 |
|---|---|---|
| 原生 ELF/PE | 直接 | 本流程①–⑤ |
| Android | [`android-re-sop.md`](android-re-sop.md)（jadx/apktool/.so） | 對 native `.so` 走本流程；Java 層看 sink |
| iOS | [`ios-re-sop.md`](ios-re-sop.md)（解密 IPA） | Mach-O 走本流程 |
| 韌體 | [`firmware-re-sop.md`](firmware-re-sop.md)（binwalk 抽出） | 對服務/解析 binary 走本流程 |

## 檢核清單 / Checklist
- [ ] 攻擊面入口清單（輸入從哪進）
- [ ] 危險 sink xref 清單
- [ ] 至少一條「輸入→sink」資料流
- [ ] 可達性已用符號執行或 fuzzing 證明
- [ ] 實驗室可重現 PoC（輸入＋崩潰狀態）
- [ ] 若為他人系統→走負責任揭露，未擴大測試

## 深入 / Go deeper
- [angr 範例](https://github.com/angr/angr-examples) · [AFL++](https://github.com/AFLplusplus/AFLplusplus)
- 《The Art of Software Security Assessment》（sink/稽核思路的經典）
- 論文依據見 [`../references/re-papers.md`](../references/re-papers.md)
