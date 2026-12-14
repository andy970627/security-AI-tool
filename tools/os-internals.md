# 作業系統內部機制 / OS Internals (Windows & macOS)

> 研究/防禦與逆向都需要的底層知識。見 [`../DISCLAIMER.md`](../DISCLAIMER.md)。低階基礎見 [`re-foundations.md`](re-foundations.md)。

逆向、鑑識、偵測工程都建立在對 OS 內部的理解上。Linux 散見各處，這裡補 **Windows 內部**與 **macOS 安全**。

## Windows 內部 / Windows internals

| 主題 | 為什麼重要 |
|---|---|
| **行程/執行緒/控點** | 注入、竊 token、持久化都操作這些物件 |
| **PE 載入與 API** | 逆向、免殺、ETW/AMSI 繞過都在這層 |
| **登錄/服務/排程/WMI** | 常見持久化與橫向落點 |
| **權杖與權限** | 提權（SeDebug/SeImpersonate）、UAC |
| **ETW / AMSI** | 偵測遙測來源，也是攻擊者想關的對象 |
| **LSASS/認證** | 憑證竊取與保護（Credential Guard） |

## macOS 安全 / macOS security

| 主題 | 重點 |
|---|---|
| **TCC** | 隱私授權框架，常被繞以取存取權 |
| **Gatekeeper / 公證 / 隔離旗標** | 下載程式的信任鏈 |
| **SIP / 簽章** | 系統完整性保護、程式碼簽章 |
| **Endpoint Security Framework** | 偵測遙測（EDR 基礎） |
| **persistence** | LaunchAgents/Daemons、登入項 |

## 工具 / Tools

| 工具 | 用途 | 連結 |
|---|---|---|
| **Sysinternals** | Process Explorer/Monitor、Autoruns（Windows） | [docs](https://learn.microsoft.com/sysinternals/) |
| **WinDbg** | Windows 核心/使用者態除錯 | [docs](https://learn.microsoft.com/windows-hardware/drivers/debugger/) |
| **ETW Explorer / SilkETW** | 看 ETW 遙測 | [github](https://github.com/mandiant/SilkETW)（⚠ 已封存，仍可用但不再更新） |
| **objective-see 工具** | macOS 監控（KnockKnock、BlockBlock） | [objective-see.org](https://objective-see.org/) |

## 深入 / Go deeper

- 《Windows Internals》（Russinovich 等）
- [Objective-See（macOS 安全研究）](https://objective-see.org/)
