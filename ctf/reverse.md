# CTF — Reverse（逆向工程 / Reverse Engineering）

拆解程式（通常沒原始碼），搞懂它的邏輯——例如它怎麼驗證密碼，反推出正確輸入。完整流程見 [`../sop/reverse-engineering-sop.md`](../sop/reverse-engineering-sop.md)。

> 想把深度拉高（看懂底層、對 app/binary 找漏洞點）：底層基礎與學習梯見 [`../tools/re-foundations.md`](../tools/re-foundations.md)；從逆向找漏洞的管線見 [`../sop/vuln-discovery-from-re-sop.md`](../sop/vuln-discovery-from-re-sop.md)；工具全表見 [`../tools/reverse-engineering.md`](../tools/reverse-engineering.md)。

## 常見題型 / Common tasks

- 找出通過檢查的**正確輸入 / 序號**（crackme）
- 還原被**混淆 / 加殼（packed）**的邏輯
- 分析**自製加密**演算法並逆算
- 繞過**反除錯（anti-debug）**
- 各平台：Linux ELF、Windows PE、.NET、Android APK、WASM

## 核心工具 / Tools

| 工具 | 用途 | 連結 |
|---|---|---|
| **Ghidra** | 免費反編譯神器（NSA 開源） | [ghidra-sre.org](https://ghidra-sre.org/) |
| **IDA Free** | 業界標準反組譯/反編譯 | [hex-rays](https://hex-rays.com/ida-free/) |
| **radare2 / rizin + Cutter** | 開源逆向框架 + GUI | [r2](https://github.com/radareorg/radare2) · [rizin](https://rizin.re/) · [Cutter](https://cutter.re/) |
| **Binary Ninja** | 現代反編譯（付費；v4.0+ 有免費非商用版） | [binary.ninja](https://binary.ninja/) · [free](https://binary.ninja/free/) |
| **x64dbg** | Windows 動態除錯 | [x64dbg.com](https://x64dbg.com/) |
| **gdb + pwndbg** | Linux 動態除錯 | [pwndbg](https://github.com/pwndbg/pwndbg) |
| **dnSpyEx / ILSpy** | .NET 反編譯（原 dnSpy 已封存，改用維護中的 dnSpyEx） | [dnSpyEx](https://github.com/dnSpyEx/dnSpy) · [ILSpy](https://github.com/icsharpcode/ILSpy) |
| **JADX** | Android APK 反編譯 | [github](https://github.com/skylot/jadx) |
| **angr** | 符號執行，自動解約束 | [github](https://github.com/angr/angr) |
| **frida** | 動態插樁 / hook | [frida.re](https://frida.re/) |
| 輔助 | `strings` `file` `objdump` `ltrace` `strace` `nm` | 內建 |

## 速查 / Quick approach

1. `file` 看類型、`strings` 撈字串（常直接看到 flag 片段或提示）。
2. 丟進 Ghidra/IDA 看 `main`，找**比較字串/判斷**的地方。
3. **靜態看不懂就動態**：下斷點、看暫存器與記憶體（gdb/x64dbg）。
4. 自製演算法 → 用 Python 重寫並**逆算**；約束複雜 → 丟 **angr** 或 **z3**。
5. 反除錯 → patch 掉檢查（NOP），或用 frida hook 繞過。

## 深入 / Go deeper

- [crackmes.one](https://crackmes.one/) — 大量逆向練習題
- [Nightmare](https://guyinatuxedo.github.io/) — 逆向/pwn 課程
- [Begin.RE](https://www.begin.re/) — x86 逆向入門
- [wtsxDev / reverse-engineering](https://github.com/wtsxDev/reverse-engineering) — 工具清單
