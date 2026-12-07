# SOP：Android App 逆向 / Android App RE

> **只對自有 App、刻意脆弱靶 App、或已獲授權的目標操作。** 見 [`../DISCLAIMER.md`](../DISCLAIMER.md)。工具見 [`../tools/reverse-engineering.md`](../tools/reverse-engineering.md)；找漏洞接 [`vuln-discovery-from-re-sop.md`](vuln-discovery-from-re-sop.md)；底層見 [`../tools/re-foundations.md`](../tools/re-foundations.md)。上游方法論：OWASP MASTG。

Android app 逆向分兩層：**Dalvik/Java 層**（多數邏輯）與 **native `.so` 層**（ARM，敏感邏輯常藏這）。術語：**APK**（Android 安裝包）、**smali**（Dalvik 位元組碼的組語）、**DEX**（Dalvik Executable）、**SSL pinning**（App 寫死只信特定憑證，擋攔截）。

## 工具 / Tools

| 工具 | 用途 | 連結 |
|---|---|---|
| **apktool** | 解包資源、smali、`AndroidManifest.xml` | [apktool.org](https://apktool.org/) |
| **jadx / jadx-gui** | DEX→Java 反編譯 | [github](https://github.com/skylot/jadx) |
| **Frida** | 動態 hook、繞過偵測（v17.x，API 有破壞性改動） | [frida.re](https://frida.re/) |
| **objection** | Frida 之上的免 root 操作（pinning/root 偵測繞過、記憶體） | [github](https://github.com/sensepost/objection) |
| **MobSF** | 自動化靜態＋動態＋惡意分析報告 | [github](https://github.com/MobSF/Mobile-Security-Framework-MobSF) |
| **Ghidra** | 分析 native `.so`（ARM/AArch64） | [ghidra-sre.org](https://ghidra-sre.org/) |
| **JEB**（商用，社群版免費） | 混淆/加殼 Dalvik＋native 深度分析 | [pnfsoftware.com](https://www.pnfsoftware.com/jeb/) |

## 流程 / Workflow

```
1. 取 APK：自有裝置 adb pull，或靶 App 的官方下載
2. 解包：apktool d app.apk → 看 AndroidManifest.xml（權限、exported 元件、deep link、minSdk）
3. 反編譯：jadx-gui app.apk → 讀 Java，定位敏感邏輯（登入、加密、金鑰、授權）
4. 攻擊面盤點：
   - exported Activity/Service/Receiver/Provider（可被其他 App 觸發）
   - deep link / intent filter（外部可控輸入入口）
   - WebView（JavaScriptInterface、載入外部 URL）
   - IPC、檔案/SharedPreferences、硬編碼祕密
   - native 函式（JNI）→ 抽 lib/*.so 丟 Ghidra
5. 動態：裝到裝置/模擬器，Frida + objection hook：
   - 繞過 SSL pinning 看流量、hook 加解密看明文、繞 root/偵測
6. 自動掃：MobSF 跑一份靜態＋動態報告，對照手動發現
7. 找漏洞：對可控輸入入口與 native sink 走 vuln-discovery-from-re-sop.md
```

常用指令：

```bash
apktool d app.apk -o app_src
jadx-gui app.apk
# objection（需 Frida server 在裝置上）
objection -g com.target.app explore
# 進 objection 後：android sslpinning disable / android root disable
```

## 實驗室走查 / Lab walkthrough
- 刻意脆弱靶 App：**DIVA**（Damn Insecure and Vulnerable App）、**InsecureBankv2**、OWASP **MASTG crackmes**。
- 練法：對 DIVA 找出硬編碼金鑰與不安全儲存，再用 Frida 繞過一個 root 偵測，最後把一個 native crackme 的 `.so` 丟 Ghidra 逆算。

## 深入 / Go deeper
- [OWASP MASTG / MASVS](https://mas.owasp.org)
- [jadx](https://github.com/skylot/jadx) · [objection](https://github.com/sensepost/objection)
