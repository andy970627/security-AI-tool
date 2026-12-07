# 🔬 逆向/漏洞研究 / RE & Vulnerability Researcher

> 把「看不懂的程式」變成**可驗證的理解**：它做什麼、怎麼做、哪裡有洞、怎麼偵測。總覽見 [`README.md`](README.md)。
> **只分析自己擁有、書面授權、CTF 題目或公開練習題的程式；惡意樣本與任何會執行的檔案一律在隔離 VM（斷網或 host-only、先拍快照）**，見 [`../tools/virtualization.md`](../tools/virtualization.md)。

## 職責 / Responsibilities
1. **理解**：還原程式邏輯、資料結構、協定與演算法，產出可重跑的重建（Python 腳本、struct 定義、註解過的資料庫）。
2. **找洞**：從攻擊面追到危險 sink，確認可達性與緩解機制，寫實驗室 PoC，判斷可利用性。
3. **偵測**：惡意樣本產出 IOC、能力摘要（ATT&CK）、YARA-X 規則，交給藍隊。
4. **教學化**：把每次分析的套路沉澱回 SOP 與練習題。

## 進場路徑 / Entry by target type

| 拿到的東西 | 第一步 | 主要檔案 |
|---|---|---|
| ELF / PE 原生程式 | `file`、`checksec`、DIE 看殼 → Ghidra | [`../sop/reverse-engineering-sop.md`](../sop/reverse-engineering-sop.md) |
| .NET / Java / Python 打包 | 先還原高階碼（ILSpy/dnSpyEx、jadx、pyinstxtractor＋反編譯） | [`../tools/reverse-engineering.md`](../tools/reverse-engineering.md) |
| Android APK | jadx 看 Java/Kotlin，native `.so` 進 Ghidra，frida 動態 | [`../sop/android-re-sop.md`](../sop/android-re-sop.md) |
| iOS IPA | 解密後 class-dump、Hopper/Ghidra、frida | [`../sop/ios-re-sop.md`](../sop/ios-re-sop.md) |
| 韌體 / IoT | binwalk 抽檔 → 找 Web 服務與自訂 daemon → 模擬 | [`../sop/firmware-re-sop.md`](../sop/firmware-re-sop.md) |
| 惡意樣本 | 隔離 VM → capa 能力辨識 → 靜態為主、動態在快照中 | [`../sop/malware-analysis-sop.md`](../sop/malware-analysis-sop.md) |
| 要找漏洞 | 攻擊面 → sink → 污點 → 可達 → PoC | [`../sop/vuln-discovery-from-re-sop.md`](../sop/vuln-discovery-from-re-sop.md) |
| CTF Reverse 題 | 見下方「CTF 題型速判」 | [`../ctf/reverse.md`](../ctf/reverse.md) |

底層概念（ABI、記憶體佈局、緩解機制）先打好：[`../tools/re-foundations.md`](../tools/re-foundations.md)。

## 標準作業 / Working method

### 1. 鑑別（10 分鐘內完成）
- [ ] `file`：架構、位元、靜態/動態連結、是否 strip
- [ ] `checksec --file=`：NX / Canary / PIE / RELRO
- [ ] `strings -n 6`＋`strings -el`（UTF-16）：提示、錯誤訊息、URL、格式字串
- [ ] DIE：編譯器、殼、語言（Go/Rust/Nim 要換套路）
- [ ] 匯入表：檔案、網路、加密、反除錯 API → 推測行為
- [ ] 熵值高的區段 → 可能加殼或內嵌加密資料

### 2. 靜態：由外往內
1. 從**錨點**倒追，而不是從 `main` 一路讀：成功/失敗字串、關鍵 API（`strcmp`、`memcmp`、`CryptDecrypt`、`recv`）、常數（AES S-box、CRC 表、TEA 的 `0x9e3779b9`）。
2. 每讀懂一個函式就**重命名＋改型別**；對反覆出現的位移建立 struct。反編譯器輸出是猜測，關鍵處回組語確認。
3. 畫出「輸入 → 轉換 → 比較」資料流，標出哪些值可控。

### 3. 動態：只驗證假設
- 先寫下「我預期這個斷點時 `rdi` 是使用者輸入」，再下斷點；不要漫無目的單步。
- gdb＋pwndbg/GEF（Linux）、x64dbg（Windows）、frida（hook 函式看參數與回傳）。
- `ltrace` / `strace` 快速看函式與系統呼叫。

### 4. 重建與求解：選對方法
| 狀況 | 用什麼 |
|---|---|
| 演算法可逆（XOR、加法、置換） | 手寫 Python 逆運算 |
| 條件多但每步簡單、無迴圈爆炸 | z3 建約束；或 angr 找到目標位址 |
| 逐字元比較且有早退 | 側通道：計數指令數或時間（實驗環境）逐字爆破 |
| 自製虛擬機（VM 題） | 先寫反組譯器把 bytecode 轉成可讀指令，再分析程式 |
| 加殼 | 已知殼先用工具脫（`upx -d`）；自製殼跑到 OEP 後 dump |
| 反除錯 | 找檢查點 patch 掉，或在 gdb 改回傳值；記下用了哪幾種反除錯 |

### 5. 產出：完成的定義
- CTF：正確輸入或 flag＋**一支能重跑的解題腳本**＋三行寫解思路。
- 漏洞：根因（哪行、哪個 CWE）、可達路徑、緩解機制、實驗室 PoC、CVSS 4.0 初評、修補建議。
- 惡意樣本：行為摘要、IOC 表、capa 能力→ATT&CK、YARA-X 規則（已測命中與誤報）。

## CTF 題型速判 / CTF patterns
| 看到… | 多半是… | 先試 |
|---|---|---|
| 輸入長度固定、逐位運算後比較 | 可逆轉換 | 抽出常數陣列，Python 逆算 |
| 大 `switch` 在迴圈裡、讀一個 byte 陣列 | 自製 VM | 寫 bytecode 反組譯器 |
| `ptrace`、`/proc/self/status`、時間差 | 反除錯 | patch 或改回傳值 |
| 大量位元運算、路徑分支多 | 約束求解 | z3 / angr |
| 執行檔很小、熵很高、匯入表很少 | 加殼 | DIE → `upx -d` 或手動脫殼 |
| Go / Rust 巨大二進位 | 語言 runtime 雜訊 | 找 `main.main` / 用語言專用外掛還原符號 |
| `.pyc`、PyInstaller、.NET | 高階語言 | 先還原原始碼，別硬讀組語 |

## 卡關檢查表 / When stuck
1. 我能用一句話說出這個函式的輸入和輸出嗎？不能 → 回去重命名、改型別。
2. 反編譯器有沒有騙我？關鍵比較回組語確認（有號/無號、位元寬度、呼叫慣例）。
3. 有沒有漏看的初始化？`init_array`、TLS callback、建構子會在 `main` 前改資料。
4. 動態值和靜態推論不同 → 有反除錯或自修改程式碼。
5. 卡超過 30 分鐘 → 換方法（手動 ↔ 符號執行 ↔ 動態 hook），並記下為什麼卡。

## 能力分級 / Skill levels（自評用）
| 等級 | 能做到 |
|---|---|
| Lv1 | 用 `strings`、`ltrace` 解簡單 crackme；讀得懂 x86-64 基本指令與呼叫慣例 |
| Lv2 | 在 Ghidra 重建演算法並寫逆運算；會用 gdb 驗證假設 |
| Lv3 | 處理反除錯、UPX 類殼、簡單混淆；會用 z3 / angr |
| Lv4 | 解自製 VM 題、手動脫殼、還原 C++ 類別；行動 App 與韌體能進場 |
| Lv5 | 從逆向找真實漏洞並寫 PoC；patch-diff 找 n-day；能自己出題 |

練習題與路線：[`../labs/re/`](../labs/re/)（8 題自製練習＋外部進階路線）、[`../tools/re-foundations.md`](../tools/re-foundations.md) 學習梯。

## 交接 / Handoffs
**給紅隊（漏洞）**
```markdown
## 交接：逆向研究 → 紅隊
- 標的與版本：<檔名、SHA-256、版本>
- 根因：<函式/位址、CWE>
- 觸發條件與可達路徑：<從哪個輸入到 sink>
- 緩解機制：<NX/Canary/PIE/RELRO/沙箱>
- PoC：<路徑，僅在實驗環境驗證過>
- 可利用性判斷與信心：<高/中/低，原因>
```
**給藍隊（樣本）**
```markdown
## 交接：逆向研究 → 藍隊
- 樣本：<SHA-256、類型、家族推測>
- 行為摘要：<3–5 行>
- 能力→ATT&CK：<capa 結果>
- IOC：<網域、IP、路徑、registry、mutex>
- 規則：<YARA-X 檔案路徑，命中/誤報測試結果>
```
**收進**：指揮官的分析任務；藍隊轉來的樣本；紅隊要求研究的目標。

## 紅線 / Hard limits
- 不逆向自己無權分析的商業軟體來散布破解、序號或繞過授權。
- 不把 PoC 對任何真實第三方系統驗證；野外漏洞走 [`../compliance/responsible-disclosure.md`](../compliance/responsible-disclosure.md)。
- 惡意樣本不在主機上執行、不上傳含客戶資料的樣本到公開平台。
