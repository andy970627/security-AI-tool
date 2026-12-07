# 形式化方法與驗證 / Formal Methods & Verification

> 用數學證明「程式/協定不會出某類錯」。高保證軟體、密碼協定、智能合約會用。見 [`../DISCLAIMER.md`](../DISCLAIMER.md)。程式分析見 [`../sop/program-analysis-techniques.md`](../sop/program-analysis-techniques.md)。

形式化方法＝用數學嚴謹地規約與驗證系統性質。測試只能顯示「有 bug」，形式化驗證能證明「某類 bug 不存在」（在模型假設內）。

## 類型 / Types

| 類型 | 做什麼 | 工具 |
|---|---|---|
| **模型檢查 Model checking** | 窮舉狀態空間驗證性質 | TLA+/TLC、SPIN、CBMC |
| **定理證明 Theorem proving** | 互動式/半自動證明 | Coq、Isabelle/HOL、Lean、F* |
| **符號執行 / 抽象詮釋** | 以符號/抽象域推導可達性 | angr、KLEE（見程式分析） |
| **SMT 求解** | 判斷邏輯約束可滿足性（底層引擎） | Z3 |

## 資安應用 / Security uses

| 領域 | 例子 |
|---|---|
| **協定驗證** | TLS、Signal、鑑別協定的安全性證明（Tamarin、ProVerif） |
| **密碼實作** | 驗證常數時間、正確性（HACL*、Fiat-Crypto） |
| **智能合約** | 證明不變量（Certora、Foundry invariant，見 [`../appsec/web3.md`](../appsec/web3.md)） |
| **核心/系統** | seL4 微核心的功能正確性證明 |
| **漏洞發掘** | 有界模型檢查找記憶體錯（CBMC） |

## 工具 / Tools

| 工具 | 用途 | 連結 |
|---|---|---|
| **Z3** | SMT 求解器（很多工具的底層） | [github](https://github.com/Z3Prover/z3) |
| **TLA+** | 規約並模型檢查並行/分散式設計 | [site](https://lamport.azurewebsites.net/tla/tla.html) |
| **Tamarin / ProVerif** | 密碼協定驗證 | [tamarin](https://tamarin-prover.com/) |
| **CBMC** | C/C++ 有界模型檢查 | [github](https://github.com/diffblue/cbmc) |

## 什麼時候值得 / When to use

- 錯誤代價極高（航太、醫療、核心、金鑰、鏈上資金）。
- 並行/分散式設計（TLA+ 很適合在寫 code 前抓設計缺陷）。
- 密碼協定/實作要可證明安全。
- 一般應用用 fuzzing＋測試 CP 值更高（見 [`../tools/fuzzing.md`](../tools/fuzzing.md)）。

## 深入 / Go deeper

- [Learn TLA+](https://learntla.com/)
- [Software Foundations（Coq）](https://softwarefoundations.cis.upenn.edu/)
