# 郵件安全 / Email Security

> 防禦導向：郵件是最常見入侵入口。見 [`../DISCLAIMER.md`](../DISCLAIMER.md)。攻擊面見 [`../red-team/initial-access.md`](../red-team/initial-access.md)。

郵件安全兩件事：**驗證寄件者真偽（認證協定）**與**分析可疑郵件（事件）**。

## 三大認證協定 / Authentication

| 協定 | 作用 |
|---|---|
| **SPF** | 宣告哪些 IP 可代表本網域寄信 |
| **DKIM** | 用私鑰簽章郵件，收件方用 DNS 公鑰驗章（防竄改/偽冒） |
| **DMARC** | 宣告 SPF/DKIM 失敗時怎麼辦（none/quarantine/reject）＋報告 |

> 進一步：**BIMI**（通過 DMARC 才顯示品牌 logo）、**MTA-STS / TLS-RPT**（強制傳輸加密）。自家網域應設到 **DMARC p=reject** 才真正防冒名。

## 釣魚郵件分析 / Phishing triage（藍隊）

```
1. 取原始郵件（.eml / 原始標頭），勿直接點連結
2. 標頭：看 Received 鏈、SPF/DKIM/DMARC 結果、Return-Path 與 From 是否一致
3. 連結：用沙箱/urlscan 展開，看最終落地與相似網域（typosquatting）
4. 附件：在隔離 VM 靜態分析（見 ../sop/malware-analysis-sop.md）
5. 擴散：SIEM 搜同批收件者，必要時全域下架（走 SOAR playbook）
```

## 工具 / Tools

| 工具 | 用途 | 連結 |
|---|---|---|
| **DMARC 檢測** | 查網域 SPF/DKIM/DMARC 設定 | [MXToolbox](https://mxtoolbox.com/) |
| **urlscan.io** | 安全展開可疑連結 | [urlscan.io](https://urlscan.io/) |
| **Thunderbird / 原始標頭** | 取 .eml 與標頭 | — |
| **PhishTool / Sublime** | 郵件分析平台 | [sublime](https://sublime.security/) |

## 深入 / Go deeper

- [DMARC.org](https://dmarc.org/)
- [M3AAWG 最佳實務](https://www.m3aawg.org/published-documents)
