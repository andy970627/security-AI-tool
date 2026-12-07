# 程式分析技術 / Program Analysis Techniques

> 找漏洞的「怎麼做」工具箱——每項技術：**是什麼／何時用／工具／代表論文**。配合 [`vuln-discovery-from-re-sop.md`](vuln-discovery-from-re-sop.md) 使用。僅限自有/授權/CTF，見 [`../DISCLAIMER.md`](../DISCLAIMER.md)。完整論文清單見 [`../references/re-papers.md`](../references/re-papers.md)。

## 技術對照 / At a glance

| 技術 | 何時用 | 代表工具 |
|---|---|---|
| 污點分析 Taint | 想知道「可控輸入會流到哪個 sink」 | Ghidra 11.4 taint、CTADL、AngryGhidra、libdft |
| 符號/concolic 執行 | 要求出「能走到某點/繞過檢查」的輸入 | angr、Triton、KLEE、SymCC/SymQEMU |
| 覆蓋導向 Fuzzing | parser/格式/協定，讓它自己撞 crash | AFL++、LibAFL、honggfuzz |
| 定向 Fuzzing | 已知可疑位置（如 patch 點），要導過去 | AFLGo |
| 二進位相似度/patch-diff | 找 n-day、跨架構找同一 bug、比對修補 | BinDiff、Diaphora、jTrans |
| 模擬輔助 | 無原生硬體（韌體/shellcode/反分析） | Qiling、Unicorn、QEMU |
| LLM 輔助 | 批次命名/摘要反編譯、加速理解 | Gepetto、LLM4Decompile、GhidraMCP |

## 1. 污點分析 / Taint analysis
**是什麼**：標記「來自外界」的資料，追蹤它在程式裡流到哪。**何時用**：想確認某 sink 的危險引數是否可控、縮小要看的程式碼。
- 工具：Ghidra 11.4 反編譯器污點支援、[CTADL](https://github.com/sandialabs/ctadl)、[AngryGhidra](https://github.com/Nalen98/AngryGhidra)、[libdft](https://www.cs.columbia.edu/~angelos/Papers/2012/libdft_vee2012.pdf)（動態）。
- 論文地基：Schwartz et al. *All You Ever Wanted to Know About DTA & FSE*（IEEE S&P 2010）；TaintCheck（NDSS 2005）。

## 2. 符號 / concolic 執行 / Symbolic & concolic execution
**是什麼**：把輸入當成符號、沿路收集約束，用 solver 求出能走特定路徑的具體輸入。**何時用**：fuzzing 卡在複雜檢查（magic bytes、checksum、巢狀條件）時。
- 工具：[angr](https://github.com/angr/angr)、[Triton](https://github.com/JonathanSalwan/Triton)、[KLEE](https://github.com/klee/klee)（原始碼層）、SymCC/SymQEMU（編譯式、快）。
- 論文：KLEE（OSDI 2008）、Mayhem（S&P 2012）、angr SoK（S&P 2016）、Driller（NDSS 2016）、QSYM（USENIX 2018）。
- 代價：路徑爆炸；對大型程式常只用在「局部難關」，與 fuzzing 混合（hybrid）。

## 3. 覆蓋導向 Fuzzing / Coverage-guided fuzzing
**是什麼**：大量變異輸入＋覆蓋率回饋，自動撞出記憶體錯誤。**何時用**：有明確輸入介面（檔案/封包/stdin）的 parser。
- 工具：[AFL++](https://github.com/AFLplusplus/AFLplusplus)、[LibAFL](https://github.com/AFLplusplus/LibAFL)、[honggfuzz](https://github.com/google/honggfuzz)、libFuzzer（搭 sanitizer ASan/UBSan）。
- 做法：寫 harness 餵輸入 → 跑 → 以 ASan 捕捉並去重 crash → 最小化 → 定位根因。
- 論文：AFLFast（CCS 2016）、REDQUEEN（NDSS 2019）、評估嚴謹性 Klees et al.（CCS 2018）、SoK（S&P 2024）。

## 4. 定向 Fuzzing / Directed greybox fuzzing
**是什麼**：把 fuzzing 導向特定程式位置。**何時用**：已知可疑點（patch diff 找到的修補處、某危險 sink），要快速重現。
- 工具：[AFLGo](https://github.com/aflgo/aflgo)（經典基線，CCS 2017；近年有後繼研究）。

## 5. 二進位相似度 / patch-diff / n-day
**是什麼**：比對兩個 binary（或修補前後）找相同/被改動的函式。**何時用**：找被悄悄修掉的漏洞（n-day）、跨韌體找同一個脆弱函式。
- 工具：[BinDiff](https://github.com/google/bindiff)（已開源 v8）、[Diaphora](https://github.com/joxeankoret/diaphora)（含「可能被修補的漏洞」偵測）；學習式：jTrans、SAFE、Gemini。
- 論文：Gemini（CCS 2017）、jTrans（ISSTA 2022）、相似度量測 benchmark（USENIX 2022）。

## 6. 模擬輔助分析 / Emulation-assisted
**是什麼**：沒有原生硬體也能把程式碼跑起來、hook、fuzz。**何時用**：韌體、shellcode、反分析樣本。
- 工具：[Qiling](https://github.com/qilingframework/qiling)、[Unicorn](https://www.unicorn-engine.org/)、[QEMU](https://www.qemu.org/)。
- 論文（韌體）：Firmadyne（NDSS 2016）、Firm-AFL（USENIX 2019）、HALucinator/P2IM/Fuzzware（USENIX 2020–22）。

## 7. LLM 輔助逆向 / LLM-assisted RE
**是什麼**：用大型語言模型批次重命名/摘要反編譯函式、草擬分析。**何時用**：加速「讀懂一堆函式」的苦工；**務必人工覆核**（模型會自信地編）。
- 工具：[Gepetto](https://github.com/JusticeRage/Gepetto)（IDA）、[LLM4Decompile](https://github.com/albertan017/LLM4Decompile)、[GhidraMCP](https://github.com/LaurieWired/GhidraMCP)、[ida-pro-mcp](https://github.com/mrexodia/ida-pro-mcp)（GUI 外掛版將棄用→改 headless `idalib-mcp`，需 IDA Pro 8.3+、不支援 IDA Free）。
- 論文正反都讀：LLM4Decompile（EMNLP 2024）、DeGPT（NDSS 2024）；**懷疑論對照** Ullah et al.（IEEE S&P 2024，「LLM 目前還不能可靠判斷漏洞」）。

## 深入 / Go deeper
- 完整論文清單與連結見 [`../references/re-papers.md`](../references/re-papers.md)
- 工具安裝見 [`../tools/reverse-engineering.md`](../tools/reverse-engineering.md)
