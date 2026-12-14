# 逆向工程工具 / Reverse Engineering Tools

工具參考表。**底層基礎與學習梯**見 [`re-foundations.md`](re-foundations.md)；CTF 解題角度見 [`../ctf/reverse.md`](../ctf/reverse.md)；通用流程見 [`../sop/reverse-engineering-sop.md`](../sop/reverse-engineering-sop.md)；各平台（Android/iOS/韌體）與**找漏洞**流程見 [`../sop/`](../sop/) 的 `android-re-sop` / `ios-re-sop` / `firmware-re-sop` / `vuln-discovery-from-re-sop`；程式分析技術見 [`../sop/program-analysis-techniques.md`](../sop/program-analysis-techniques.md)。

## 反組譯 / 反編譯 Disassembler / Decompiler

| 工具 | 說明 | 連結 |
|---|---|---|
| **Ghidra** | NSA 開源，含反編譯器，免費首選（v11.4 需 JDK 21；反編譯器含污點引擎） | [ghidra-sre.org](https://ghidra-sre.org/) · [github](https://github.com/NationalSecurityAgency/ghidra) |
| **IDA (Hex-Rays)** | 業界標準。⚠ 2024/9 起改**訂閱制**、現行 9.x（Pro 內含全架構反編譯器）；IDA Free 為 x86/x64、非商用 | [hex-rays](https://hex-rays.com/ida-free/) |
| **radare2 / rizin** | 開源 CLI 框架 | [r2](https://github.com/radareorg/radare2) · [rizin](https://rizin.re/) |
| **Cutter** | rizin 的 GUI | [cutter.re](https://cutter.re/) |
| **Binary Ninja** | 現代化反編譯；**自 v4.0 起有免費非商用版** | [binary.ninja](https://binary.ninja/) · [free](https://binary.ninja/free/) |

## 動態除錯 Debugger

| 工具 | 平台 | 連結 |
|---|---|---|
| **gdb + pwndbg / GEF** | Linux | [pwndbg](https://github.com/pwndbg/pwndbg) · [GEF](https://github.com/hugsy/gef) |
| **x64dbg** | Windows | [x64dbg.com](https://x64dbg.com/) |
| **frida** | 跨平台動態插樁 / hook（⚠ v17 有破壞性 API 改動，舊腳本留意） | [frida.re](https://frida.re/) |

## 特定平台 Platform-specific

| 工具 | 目標 | 連結 |
|---|---|---|
| **dnSpyEx / ILSpy** | .NET | [dnSpyEx](https://github.com/dnSpyEx/dnSpy) · [ILSpy](https://github.com/icsharpcode/ILSpy) |
| **JADX / apktool** | Android APK | [jadx](https://github.com/skylot/jadx) · [apktool](https://apktool.org/) |
| **Hopper** | macOS / iOS | [hopperapp.com](https://www.hopperapp.com/) |

> ⚠ 原 `dnSpy/dnSpy` 自 2020/12 封存唯讀；改用維護中的 **dnSpyEx**。

## 輔助 / 自動化 Helpers

| 工具 | 用途 | 連結 |
|---|---|---|
| **angr** | 符號執行，自動求解輸入 | [github](https://github.com/angr/angr) |
| **Detect It Easy (DIE)** | 偵測加殼/編譯器 | [github](https://github.com/horsicq/Detect-It-Easy) |
| **UPX** | 常見殼，可直接解壓 | [upx.github.io](https://upx.github.io/) |
| 內建 | `strings` `file` `objdump` `nm` `ltrace` `strace` `readelf` | — |

## 模擬 Emulation

| 工具 | 用途 | 連結 |
|---|---|---|
| **Qiling** | OS 感知二進位模擬框架（跑韌體/樣本、hook syscall） | [github](https://github.com/qilingframework/qiling) |
| **Unicorn** | 輕量 CPU 模擬引擎 | [unicorn-engine.org](https://www.unicorn-engine.org/) |
| **Capstone / Keystone** | 反組譯 / 組譯框架（工具鏈底層） | [Capstone](https://www.capstone-engine.org/) · [Keystone](https://github.com/keystone-engine/keystone)（⚠ 原官網網域已被轉向賭博網站，勿點；改用 GitHub） |

## 比對 / n-day Diffing

| 工具 | 用途 | 連結 |
|---|---|---|
| **BinDiff** | 圖式二進位比對（patch-diff / n-day 核心；已開源 v8） | [github](https://github.com/google/bindiff) |
| **Diaphora** | IDA 比對外掛（含「可能被修補的漏洞」偵測） | [github](https://github.com/joxeankoret/diaphora) |

## ROP / 利用輔助

| 工具 | 用途 | 連結 |
|---|---|---|
| **ROPgadget** | 找 ROP gadget（多架構） | [github](https://github.com/JonathanSalwan/ROPgadget) |
| **ropper** | gadget 搜尋＋鏈生成 | [github](https://github.com/sashs/Ropper) |
| **one_gadget** | 找 libc 單發 `execve("/bin/sh")` gadget | [github](https://github.com/david942j/one_gadget) |

## 能力辨識 / 行為

| 工具 | 用途 | 連結 |
|---|---|---|
| **CAPA** | 規則式辨識可執行檔能力並對應 ATT&CK（原 fireeye→**mandiant**） | [github](https://github.com/mandiant/capa) |

## 行動與韌體 RE / Mobile & firmware

| 工具 | 目標 | 連結 |
|---|---|---|
| **objection** | Android/iOS 免 root 動態操作（Frida 之上） | [github](https://github.com/sensepost/objection) |
| **MobSF** | 行動 App 自動化靜/動態分析 | [github](https://github.com/MobSF/Mobile-Security-Framework-MobSF) |
| **JEB** | Android（Dalvik＋native）深度分析（商用，社群版免費） | [pnfsoftware.com](https://www.pnfsoftware.com/jeb/) |
| **frida-ios-dump** | 從越獄機 dump 解密 IPA | [github](https://github.com/AloneMonkey/frida-ios-dump) |
| **class-dump / dsdump / ipsw** | 抽 Obj-C/Swift 類別資訊 | [class-dump](https://github.com/nygard/class-dump) · [dsdump](https://github.com/DerekSelander/dsdump)（⚠ 已封存，作者建議改用 ipsw） · [ipsw](https://github.com/blacktop/ipsw)（`ipsw class-dump` / `ipsw swift-dump`） |
| **binwalk** | 韌體抽取（v3 Rust 重寫；Kali 套件 `binwalk3`） | [github](https://github.com/ReFirmLabs/binwalk) |

## LLM 輔助 / LLM-assisted（務必人工覆核）

| 工具 | 用途 | 連結 |
|---|---|---|
| **Gepetto** | IDA 的 LLM 外掛（重命名/摘要反編譯） | [github](https://github.com/JusticeRage/Gepetto) |
| **LLM4Decompile** | 反編譯 LLM（可精修 Ghidra 輸出） | [github](https://github.com/albertan017/LLM4Decompile) |
| **GhidraMCP / ida-pro-mcp** | 以 MCP 讓 LLM 操作 Ghidra/IDA（ida-pro-mcp GUI 版將棄用→`idalib-mcp`，需 IDA Pro 8.3+） | [GhidraMCP](https://github.com/LaurieWired/GhidraMCP) · [ida-pro-mcp](https://github.com/mrexodia/ida-pro-mcp) |

## 深入 / Go deeper

- 清單：[wtsxDev / reverse-engineering](https://github.com/wtsxDev/reverse-engineering)（較舊）、[ReversingID / awesome-reversing](https://github.com/ReversingID/awesome-reversing)、[0xor0ne / awesome-list](https://github.com/0xor0ne/awesome-list)
- [crackmes.one](https://crackmes.one/) — 練習題庫
- 底層基礎與學習梯 [`re-foundations.md`](re-foundations.md)；論文依據 [`../references/re-papers.md`](../references/re-papers.md)
