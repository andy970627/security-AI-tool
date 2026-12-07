# 網路基礎設施安全 / Network Infrastructure Security

> **僅限自有設備或書面授權。** 見 [`../DISCLAIMER.md`](../DISCLAIMER.md)。

邊界設備（VPN 閘道、防火牆、路由器）與核心協定（DNS/BGP）近年成攻擊重點：一個對外設備的 0-day 就直通內網。

## 攻擊面 / Attack surface

| 對象 | 風險 |
|---|---|
| **VPN/邊界設備** | 近年大量 pre-auth RCE 與認證繞過（Ivanti、Fortinet、Citrix、Palo Alto 等皆曾爆）；暴露管理介面 |
| **路由器/交換器** | 預設/弱密碼、舊韌體、SNMP community、暴露管理 |
| **DNS** | 快取投毒、子網域接管、區域轉送外洩、DNS 隧道（外洩/C2） |
| **BGP** | 路由劫持/洩漏（缺 RPKI）、對等設定錯 |
| **管理協定** | Telnet、明文 SNMP v1/2c、暴露 SSH 弱設定 |

## 工具 / Tools

| 工具 | 用途 | 連結 |
|---|---|---|
| **nmap + NSE** | 服務/版本/已知弱點腳本 | [nmap.org](https://nmap.org/) |
| **RouterSploit** | 嵌入式/路由器利用框架（授權） | [github](https://github.com/threat9/routersploit) |
| **dnsx / dnsenum** | DNS 列舉 | [github](https://github.com/projectdiscovery/dnsx) |
| **subjack / nuclei** | 子網域接管偵測 | [nuclei](https://github.com/projectdiscovery/nuclei) |
| **RPKI validator** | 檢查路由來源驗證 | — |

## SOP（自有基礎設施）

```
1. 盤點暴露面：對外設備與管理介面（Shodan/自掃），管理面不該對外
2. 版本比對：設備韌體對照廠商公告 CVE（VPN/防火牆尤其要即時修）
3. DNS 衛生：關區域轉送外洩、找無主 CNAME（子網域接管）、監控異常查詢（隧道）
4. BGP：部署 RPKI ROA、對等過濾、監控路由異常
5. 強化：停 Telnet/明文 SNMP、管理走專網/堡壘機、MFA
```

## 深入 / Go deeper

- [CISA Known Exploited Vulnerabilities（KEV，邊界設備常上榜）](https://www.cisa.gov/known-exploited-vulnerabilities-catalog)
- [MANRS（路由安全）](https://www.manrs.org/)
