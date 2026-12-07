# 逆向工程工具 / Reverse Engineering Tools

工具參考表。CTF 解題角度見 [`../ctf/reverse.md`](../ctf/reverse.md)，完整流程見 [`../sop/reverse-engineering-sop.md`](../sop/reverse-engineering-sop.md)。

## 反組譯 / 反編譯 Disassembler / Decompiler

| 工具 | 說明 | 連結 |
|---|---|---|
| **Ghidra** | NSA 開源，含反編譯器，免費首選 | [ghidra-sre.org](https://ghidra-sre.org/) |
| **IDA Free / Pro** | 業界標準 | [hex-rays](https://hex-rays.com/ida-free/) |
| **radare2 / rizin** | 開源 CLI 框架 | [r2](https://github.com/radareorg/radare2) · [rizin](https://rizin.re/) |
| **Cutter** | rizin 的 GUI | [cutter.re](https://cutter.re/) |
| **Binary Ninja** | 現代化反編譯（付費） | [binary.ninja](https://binary.ninja/) |

## 動態除錯 Debugger

| 工具 | 平台 | 連結 |
|---|---|---|
| **gdb + pwndbg / GEF** | Linux | [pwndbg](https://github.com/pwndbg/pwndbg) · [GEF](https://github.com/hugsy/gef) |
| **x64dbg** | Windows | [x64dbg.com](https://x64dbg.com/) |
| **frida** | 跨平台動態插樁 / hook | [frida.re](https://frida.re/) |

## 特定平台 Platform-specific

| 工具 | 目標 | 連結 |
|---|---|---|
| **dnSpy / ILSpy** | .NET | [dnSpy](https://github.com/dnSpy/dnSpy) |
| **JADX / apktool** | Android APK | [jadx](https://github.com/skylot/jadx) · [apktool](https://apktool.org/) |
| **Hopper** | macOS / iOS | [hopperapp.com](https://www.hopperapp.com/) |

## 輔助 / 自動化 Helpers

| 工具 | 用途 | 連結 |
|---|---|---|
| **angr** | 符號執行，自動求解輸入 | [github](https://github.com/angr/angr) |
| **Detect It Easy (DIE)** | 偵測加殼/編譯器 | [github](https://github.com/horsicq/Detect-It-Easy) |
| **UPX** | 常見殼，可直接解壓 | [upx.github.io](https://upx.github.io/) |
| 內建 | `strings` `file` `objdump` `nm` `ltrace` `strace` `readelf` | — |

## 深入 / Go deeper

- [wtsxDev / reverse-engineering](https://github.com/wtsxDev/reverse-engineering)
- [crackmes.one](https://crackmes.one/) — 練習題庫
