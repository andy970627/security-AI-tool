# 漏洞賞金與協同揭露 / Bug Bounty & Coordinated Disclosure

> 合法賺資安經驗的主要途徑。**只在授權範圍（scope）內測試**，超範圍即違法。見 [`../DISCLAIMER.md`](../DISCLAIMER.md)。野外漏洞走 [`responsible-disclosure.md`](responsible-disclosure.md)。

Bug bounty＝廠商公開授權你在**明定範圍**內找洞並回報，通過即給獎金或名譽。是把攻擊技能合法變現、累積履歷的正途。

## 平台 / Platforms

| 平台 | 說明 | 連結 |
|---|---|---|
| **HackerOne** | 最大賞金平台 | [hackerone.com](https://www.hackerone.com/) |
| **Bugcrowd** | 賞金與 VDP | [bugcrowd.com](https://www.bugcrowd.com/) |
| **Intigriti** | 歐系平台 | [intigriti.com](https://www.intigriti.com/) |
| **自管 VDP** | 廠商自建的揭露政策 | 看 `/.well-known/security.txt` |

## 鐵律 / Rules

```
1. 先讀 scope 與政策：哪些資產、哪些手法允許、哪些禁止（如 DoS、社交工程常禁）
2. 不碰 out-of-scope：越界測試不受保護，等同未授權攻擊
3. 不外洩/不破壞：PoC 點到為止，別下載真實個資、別改資料
4. 一洞一報、清楚可重現：影響、重現步驟、修補建議
5. 揭露時程照政策：修補前不公開
```

## 好報告長怎樣 / Good report

- 標題：一句話說清漏洞與影響。
- 重現：精確步驟＋最小 PoC＋環境。
- 影響：用 **CVSS v4.0** 評級（見 [`../sop/report-template.md`](../sop/report-template.md)），說明實際風險。
- 修補建議：具體、可行。

## 學習路徑 / Getting started

- 練習靶：PortSwigger Web Security Academy、HackTheBox、TryHackMe。
- 從 VDP（無獎金但低競爭）起步累積信譽，再進高獎金專案。
- 讀公開揭露報告（HackerOne Hacktivity）學真實案例。

## 深入 / Go deeper

- [security.txt 標準（RFC 9116）](https://www.rfc-editor.org/rfc/rfc9116)
- [HackerOne Hacktivity（公開報告）](https://hackerone.com/hacktivity)
