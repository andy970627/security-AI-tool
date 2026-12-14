# SOP：iOS App 逆向 / iOS App RE

> **只對自有裝置與自有/授權 App 操作；越獄自己的測試機。** 見 [`../DISCLAIMER.md`](../DISCLAIMER.md)。工具見 [`../tools/reverse-engineering.md`](../tools/reverse-engineering.md)；找漏洞接 [`vuln-discovery-from-re-sop.md`](vuln-discovery-from-re-sop.md)。上游：OWASP MASTG。

iOS 比 Android 麻煩在：App Store 的 binary 被 **FairPlay 加密**，要先在越獄機上**取得解密 IPA** 才能靜態分析。主要是 **Objective-C / Swift** 的 **Mach-O**。術語：**IPA**（iOS 安裝包）、**entitlements**（App 被授予的能力）、**class-dump**（抽 Obj-C 類別標頭）。

## 工具 / Tools

| 工具 | 用途 | 連結 | 備註 |
|---|---|---|---|
| **frida-ios-dump** | 從越獄機 dump 解密 IPA | [github](https://github.com/AloneMonkey/frida-ios-dump) | 需 frida-server 版本與主機相符 |
| **bagbak** | 較新的解密 dumper | [github](https://github.com/ChiChou/bagbak) | 對新版 iOS 相容性較佳 |
| **class-dump / dsdump / ipsw** | 抽 Obj-C（及 Swift）類別資訊 | [class-dump](https://github.com/nygard/class-dump) · [dsdump](https://github.com/DerekSelander/dsdump) · [ipsw](https://github.com/blacktop/ipsw) | class-dump 老舊；dsdump 已封存且新版 binding opcode 輸出有誤，作者建議改用 ipsw（`ipsw class-dump` / `ipsw swift-dump`） |
| **Ghidra / Hopper** | 靜態分析 Mach-O（ARM64） | [ghidra](https://ghidra-sre.org/) · [Hopper](https://www.hopperapp.com/) | |
| **Frida / objection** | 動態 hook、繞越獄偵測/pinning | [frida.re](https://frida.re/) · [objection](https://github.com/sensepost/objection) | |
| **otool / llvm-otool** | 看 Mach-O load command、加密旗標 | Xcode 工具鏈 | |

## 流程 / Workflow

```
1. 準備越獄測試機 + frida-server（版本對齊主機 frida）
2. 取解密 IPA：frida-ios-dump（或 bagbak）dump 目標 App
3. 確認已解密：otool -l App | grep -A4 LC_ENCRYPTION_INFO → cryptid 應為 0
4. 列類別：class-dump（Obj-C）；Swift 多用 dsdump + 執行期追蹤（符號常被 strip）
5. 靜態：Ghidra/Hopper 載入 Mach-O（ARM64），讀敏感邏輯、__objc/Swift metadata
6. 檢查 entitlements、Info.plist、URL scheme、Keychain 使用、ATS 設定
7. 動態：Frida/objection hook：繞越獄偵測、繞 SSL pinning、觀察加解密
8. 找漏洞：對可控輸入（URL scheme、IPC、解析）與原生 sink 走 vuln-discovery-from-re-sop.md
```

常用指令：

```bash
otool -l Payload/App.app/App | grep -A5 LC_ENCRYPTION_INFO
# objection
objection -g com.target.app explore
# 進 objection：ios sslpinning disable / ios jailbreak disable
```

## 實驗室走查 / Lab walkthrough
- 刻意脆弱靶：**DVIA-v2**（Damn Vulnerable iOS App）、OWASP **MASTG iOS crackmes**。
- 練法：在自有越獄機上 dump DVIA-v2 的解密 IPA，用 class-dump/dsdump 列類別，Ghidra 讀一段邏輯，再用 objection 繞過越獄偵測。

## 深入 / Go deeper
- [OWASP MASTG / MASVS](https://mas.owasp.org)
- [frida-ios-dump](https://github.com/AloneMonkey/frida-ios-dump) · [ipsw](https://github.com/blacktop/ipsw)（取代已封存的 dsdump）
