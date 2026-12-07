# Fuzzing / 模糊測試與漏洞研究 / Fuzzing & Vuln Research

> **僅限自有程式或授權目標。** 見 [`../DISCLAIMER.md`](../DISCLAIMER.md)。與逆向找漏洞管線相接（[`../sop/vuln-discovery-from-re-sop.md`](../sop/vuln-discovery-from-re-sop.md)、[`../sop/program-analysis-techniques.md`](../sop/program-analysis-techniques.md)）。

Fuzzing＝自動餵大量畸形輸入找崩潰/異常，是現代漏洞研究的主力。關鍵在**覆蓋率引導**（coverage-guided）與**好的語料/harness**。

## 類型 / Types

| 類型 | 說明 | 工具 |
|---|---|---|
| **覆蓋率引導** | 用執行覆蓋率演化語料（最有效） | AFL++、libFuzzer、honggfuzz |
| **語法感知** | 依格式文法產生結構化輸入 | AFL++ grammar、Domato |
| **協定/網路** | 對網路服務 fuzzing | boofuzz |
| **結構化回饋** | in-process、sanitizer 偵測記憶體錯 | libFuzzer + ASan/UBSan |

## 工具 / Tools

| 工具 | 用途 | 連結 |
|---|---|---|
| **AFL++** | 覆蓋率引導 fuzzer（主流） | [github](https://github.com/AFLplusplus/AFLplusplus) |
| **libFuzzer** | in-process fuzzing（LLVM） | [docs](https://llvm.org/docs/LibFuzzer.html) |
| **honggfuzz** | 多執行緒 fuzzer | [github](https://github.com/google/honggfuzz) |
| **boofuzz** | 網路協定 fuzzing | [github](https://github.com/jtpereyda/boofuzz) |
| **OSS-Fuzz** | Google 持續 fuzzing 開源專案 | [github](https://github.com/google/oss-fuzz) |
| **sanitizers** | ASan/UBSan/MSan 捕捉記憶體錯 | [docs](https://github.com/google/sanitizers) |

## SOP（自有程式）

```
1. 建 harness：把目標解析函式包成吃 byte buffer 的進入點
2. 編譯加 instrumentation＋sanitizer（afl-clang-fast / -fsanitize=address,fuzzer）
3. 種子語料：放幾個合法樣本（越貼近真實越好）
4. 跑：afl-fuzz -i seeds -o out -- ./target @@（或 libFuzzer 直接跑）
5. 分流：崩潰用 ASan 堆疊＋除錯器判成因與可利用性（接 vuln-discovery SOP）
6. 持續：穩定目標考慮接 OSS-Fuzz
```

## 深入 / Go deeper

- [AFL++ 文件](https://aflplus.plus/docs/)
- [Google Fuzzing（教材）](https://github.com/google/fuzzing)
