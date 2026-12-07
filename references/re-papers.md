# 逆向與漏洞發掘論文清單 / RE & Vuln-Discovery Reading List

> 給進階者的「國外論文」依據，對應各逆向/程式分析 SOP。每筆附一句貢獻、作者/年/會議與一手連結（arXiv / DOI / proceedings）。分 **seminal（奠基）** 與 **recent（近期 2023–2026）**。
>
> ⚠️ **查證聲明**：清單由研究流程以一手來源（arXiv、USENIX/NDSS/IEEE-S&P/ACM-CCS/ICSE/ISSTA/OSDI、DBLP、作者頁）比對；少數標「未二次驗證」者見文末，引用前請再確認。對應技術頁見 [`../sop/program-analysis-techniques.md`](../sop/program-analysis-techniques.md)。

## 1. 反編譯與結構化（含神經/LLM）/ Decompilation
**對應**：靜態 RE「把 stripped binary 變可讀 pseudo-C」。
- **Phoenix** — Native x86 Decompilation using Semantics-Preserving Structural Analysis. Schwartz et al. **USENIX Security 2013.** 首個語意保持的結構化反編譯。 https://www.usenix.org/conference/usenixsecurity13/technical-sessions/presentation/schwartz
- **DREAM — No More Gotos.** Yakdan et al. **NDSS 2015.** 首個無 goto、模式無關的結構化。 https://www.ndss-symposium.org/ndss2015/
- **TIE — Principled Reverse Engineering of Types.** Lee, Avgerinos, Brumley. **NDSS 2011.** 從 stripped binary 推型別的基礎。 https://www.ndss-symposium.org/wp-content/uploads/2017/09/lee.pdf
- **SAILR — Ahoy SAILR! There is No Need to DREAM of C.** Basque et al. **USENIX Security 2024.** 反轉 GCC 的 goto 轉換，DREAM 的現代解；已進 angr。 https://www.usenix.org/conference/usenixsecurity24/presentation/basque
- **LLM4Decompile.** Tan et al. **EMNLP 2024.** 首個大型開源反編譯 LLM 系列（含精修 Ghidra 輸出）。 https://arxiv.org/abs/2403.05286
- **SLaDe.** Armengol-Estapé et al. **CGO 2024.** 小型可攜反編譯器＋型別推論。 https://arxiv.org/abs/2305.12520
- **Nova.** Jiang et al. **ICLR 2025.** 組語特化 LLM，反編譯/相似度 SOTA。 https://arxiv.org/abs/2311.13721
- **DeGPT.** Hu, Liang, Chen. **NDSS 2024.** 三角色 LLM 迴圈，重命名/加註不改語意。 https://www.ndss-symposium.org/ndss-paper/degpt-optimizing-decompiler-output-with-llm/
- **DIRTY.** Chen et al. **USENIX Security 2022.** Transformer 還原變數名與型別。 https://arxiv.org/abs/2108.06363
- 工具錨點：**RetDec**（Avast，LLVM retargetable decompiler）https://github.com/avast/retdec

## 2. 符號 / concolic 執行 / Symbolic & concolic execution
**對應**：深路徑探索、「抵達被守住的 bug」。
- **DART.** Godefroid et al. **PLDI 2005.** 提出 concolic testing。 DOI 10.1145/1065010.1065036
- **KLEE.** Cadar, Dunbar, Engler. **OSDI 2008.** 符號執行引擎的參考實作。 https://www.usenix.org/legacy/events/osdi08/tech/full_papers/cadar/cadar_html/paper.html
- **SAGE — Automated Whitebox Fuzz Testing.** Godefroid, Levin, Molnar. **NDSS 2008.** 規模化 whitebox fuzzing（微軟）。
- **Mayhem.** Cha et al. **IEEE S&P 2012.** binary 上的混合符號執行，bug 附可用 exploit。
- **Veritesting / MergePoint.** Avgerinos et al. **ICSE 2014.** 靜態+動態路徑合併。 DOI 10.1145/2568225.2568293
- **angr SoK — (State of) The Art of War.** Shoshitaishvili et al. **IEEE S&P 2016.** 系統化二進位分析＋推出 angr。 https://sites.cs.ucsb.edu/~vigna/publications/2016_SP_angrSoK.pdf
- **Driller.** Stephens et al. **NDSS 2016.** fuzzing＋選擇性 concolic。 https://sites.cs.ucsb.edu/~vigna/publications/2016_NDSS_Driller.pdf
- **QSYM.** Yun et al. **USENIX Security 2018.** 混合 fuzzing 的高效 concolic 後端。 https://www.usenix.org/conference/usenixsecurity18/presentation/yun
- **SymCC.** Poeplau, Francillon. **USENIX Security 2020.** 編譯式 concolic，較 KLEE 快千倍級。 https://www.s3.eurecom.fr/docs/usenixsec20_symcc.pdf
- 綜述：**A Survey of Symbolic Execution Techniques.** Baldoni et al. **ACM CSUR 2018.** https://arxiv.org/abs/1610.00502

## 3. Fuzzing
**對應**：主力 bug 發掘；定向/結構化。
- **AFLFast.** Böhme et al. **CCS 2016.** 把覆蓋導向 fuzzing 建模成馬可夫鏈。 https://www.comp.nus.edu.sg/~abhik/pdf/CCS16.pdf
- **AFLGo — Directed Greybox Fuzzing.** Böhme et al. **CCS 2017.** 距離導向的定向 fuzzing。 https://www.comp.nus.edu.sg/~abhik/pdf/CCS17.pdf
- **VUzzer.** Rawat et al. **NDSS 2017.** 以控制/資料流特徵導引。
- **Angora.** Chen, Chen. **IEEE S&P 2018.** 位元組級污點＋梯度下降解約束。 https://arxiv.org/abs/1803.01307
- **REDQUEEN.** Aschermann et al. **NDSS 2019.** 以 input-to-state 低成本過 magic bytes/checksum。
- **Nautilus.** Aschermann et al. **NDSS 2019.** 覆蓋導向的文法（結構化）fuzzing。
- 評估方法：**Evaluating Fuzz Testing.** Klees et al. **CCS 2018.** 揭露 fuzzer 評估的常見錯誤。 https://arxiv.org/abs/1808.09700
- SoK：**Prudent Evaluation Practices for Fuzzing.** Schloegel et al. **IEEE S&P 2024.** https://arxiv.org/abs/2405.10220
- 綜述：**The Art, Science, and Engineering of Fuzzing.** Manès et al. **IEEE TSE 2021.** https://arxiv.org/abs/1812.00140

## 4. 二進位相似度 / n-day 與 patch-diff
**對應**：找被重用的脆弱函式、找修補前版本。
- **discovRE.** Eschweiler et al. **NDSS 2016.** 跨架構 bug 搜尋。
- **Genius.** Feng et al. **CCS 2016.** 韌體規模的圖特徵嵌入。 https://www.cs.ucr.edu/~heng/pubs/genius-ccs16.pdf
- **Gemini.** Xu et al. **CCS 2017.** 神經圖嵌入跨平台相似度。 https://arxiv.org/abs/1708.06525
- **Asm2Vec.** Ding et al. **IEEE S&P 2019.** 對混淆/最佳化穩健的表示學習。
- **SAFE.** Massarelli et al. **DIMVA 2019.** 自注意力函式嵌入。 https://arxiv.org/abs/1811.05296
- **jTrans.** Wang et al. **ISSTA 2022.** 跳躍感知 transformer；已知漏洞搜尋 recall ~2×。 https://arxiv.org/abs/2205.12713
- benchmark：**How Machine Learning Is Solving the Binary Function Similarity Problem.** Marcelli et al. **USENIX Security 2022.** https://www.usenix.org/conference/usenixsecurity22/presentation/marcelli

## 5. 自動化利用生成（防禦框架）/ Automated exploit generation
**對應**：可利用性分流——「這個 crash 是 bug 還是武器？」用來排修補優先序。**本庫僅取其判斷/防禦意涵，不產出武器化流程。**
- **AEG — Automatic Exploit Generation.** Avgerinos et al. **NDSS 2011.** 首個端到端自動利用生成。 https://www.ndss-symposium.org/ndss2011/aeg-automatic-exploit-generation/
- **Q — Exploit Hardening Made Easy.** Schwartz et al. **USENIX Security 2011.** 自動 ROP 合成＋對抗 W⊕X/ASLR。
- **DOP — Data-Oriented Programming.** Hu et al. **IEEE S&P 2016.** 非控制資料攻擊可達圖靈完備（破 CFI/DEP）。
- **HeapHopper.** Eckert et al. **USENIX Security 2018.** 以有界模型檢驗 allocator 可利用性。
- **ArcHeap.** Yun et al. **USENIX Security 2020.** 自動發現新的 heap 利用原語。 https://www.usenix.org/conference/usenixsecurity20/presentation/yun
- 綜述：**Survey of Automated Vulnerability Detection and Exploit Generation (Cyber Reasoning Systems).** Brooks. **arXiv 2017.** https://arxiv.org/abs/1702.06162

## 6. 韌體 / 嵌入式分析 / Firmware & embedded
**對應**：IoT/嵌入式的抽取、rehost、模擬、規模化分析。
- **FIE on Firmware.** Davidson et al. **USENIX Security 2013.** MSP430 韌體的符號執行記憶體安全檢查。
- **Avatar.** Zaddach et al. **NDSS 2014.** 模擬器＋真實硬體協同。
- **A Large-Scale Analysis of the Security of Embedded Firmwares.** Costin et al. **USENIX Security 2014.** 首個大規模韌體研究（~32k 映像）。 https://www.usenix.org/conference/usenixsecurity14/technical-sessions/presentation/costin
- **Firmadyne.** Chen et al. **NDSS 2016.** 規模化全系統韌體 rehosting 基線。 https://www.dcddcc.com/docs/2016_paper_firmadyne.pdf
- **Firm-AFL.** Zheng et al. **USENIX Security 2019.** 增強程序模擬的高吞吐韌體 fuzzing。
- **HALucinator.** Clements et al. **USENIX Security 2020.** HAL 抽象層模擬 rehost 單體韌體。
- **Fuzzware.** Scharnowski et al. **USENIX Security 2022.** 精確 MMIO 建模，15 新 bug/12 CVE。
- SoK：**Enabling Security Analyses of Embedded Systems via Rehosting.** Fasano et al. **AsiaCCS 2021.** DOI 10.1145/3433210.3453093

## 7. 污點分析與程式分析基礎 / Taint & foundations
**對應**：source→sink「可控資料流到危險 API」的理論。
- **TaintCheck.** Newsome, Song. **NDSS 2005.** 奠基的動態污點分析。
- **Dytan.** Clause et al. **ISSTA 2007.** 可設定的 DTA 框架。
- **All You Ever Wanted to Know About DTA & Forward Symbolic Execution.** Schwartz, Avgerinos, Brumley. **IEEE S&P 2010.** DTA/FSE 的形式化與陷阱，最佳單篇基礎。 https://cgi.di.uoa.gr/~thanassis/papers/symbolic.pdf
- **libdft.** Kemerlis et al. **VEE 2012.** 在未修改 binary 上的實用 DTA 引擎。 https://www.cs.columbia.edu/~angelos/Papers/2012/libdft_vee2012.pdf

## 8. Survey / SoK 入口與 LLM-for-RE（2023–2026）
**對應**：各領域「從這篇開始讀」＋新興 LLM 輔助分流（含其限制）。
- 反組譯基礎 SoK：**SoK: All You Ever Wanted to Know About x86/x64 Binary Disassembly.** Pang et al. **IEEE S&P 2021.** https://arxiv.org/abs/2007.14266
- 二進位相似度綜述：**A Survey of Binary Code Similarity.** Haq, Caballero. **ACM CSUR 2021.** https://arxiv.org/abs/1909.11424
- LLM-for-RE SoK：**Potentials and Challenges of LLMs for Reverse Engineering.** **arXiv 2025.** https://arxiv.org/abs/2509.21821
- **LLift — The Hitchhiker's Guide to Program Analysis.** Li et al. **arXiv 2023 / OOPSLA 2024.** LLM＋靜態分析找出 13 個新 Linux 核心 bug。 https://arxiv.org/abs/2308.00245
- **懷疑論對照 — LLMs Cannot Reliably Identify and Reason About Security Vulnerabilities (Yet?).** Ullah et al. **IEEE S&P 2024.** 做平衡觀點的必讀反面。 https://arxiv.org/abs/2312.12575
- **Fuzz4All.** Xia et al. **ICSE 2024.** LLM 當通用輸入產生器，跨 GCC/Clang/Z3/CVC5 找 98 bug。 https://arxiv.org/abs/2308.04748
- **ChatAFL.** Meng et al. **NDSS 2024.** LLM 導引協定 fuzzing。 https://www.ndss-symposium.org/ndss-paper/large-language-model-guided-protocol-fuzzing/

---

## ⚠️ 未二次驗證（引用前再確認）/ Not independently re-verified
以下為研究流程「高信心但未在該次抓到一手來源」者：
- SAGE 的 CACM 2012 版（NDSS 2008 版已驗證）
- Miller et al., *An Empirical Study of the Reliability of UNIX Utilities*, CACM 1990（fuzzing 起源）
- FUZE（USENIX Security 2018）、Superion（ICSE 2019）、DIRE（ASE 2019）、Costin et al. AsiaCCS 2016
- Trex、以及 Baldoni/Haq-Caballero 綜述的「期刊卷期」（arXiv 版已驗證）
- 搜尋結果中出現的 2026 arXiv 編號（如 HELIOS/BullsEye）未開啟，故**未收錄**；需要再追。

> 清單會隨閱讀更新。要我補某一類的新論文或把某篇換成期刊正式版，再說。
