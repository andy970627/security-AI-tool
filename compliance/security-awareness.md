# 人因與資安意識 / Human Factors & Security Awareness

> 人常是最弱環節，也是最後一道防線。技術再強，一次點擊就破。見 [`../DISCLAIMER.md`](../DISCLAIMER.md)。釣魚攻擊面見 [`../red-team/initial-access.md`](../red-team/initial-access.md)。

多數入侵最終經由人：釣魚、弱密碼、社交工程、設定疏忽。人因工程把「安全」設計得讓人**容易做對、難做錯**。

## 常見人因破口 / Where humans fail

| 破口 | 對策方向 |
|---|---|
| 釣魚/社交工程 | 持續演練＋好回報管道＋防釣魚 MFA |
| 弱/重用密碼 | 密碼管理器＋passkey＋長度而非複雜度 |
| 告警疲勞 | 減少誤報、自動化低風險（SOAR） |
| 影子 IT | 提供合規的好用替代，而非只禁止 |
| 設定疏忽 | 安全預設、自動化護欄（IaC/政策） |

## 有效的意識訓練 / What works

- **情境化、短、常態**：短影片/微學習勝過年度長課。
- **演練不羞辱**：釣魚演練目的是學習與量測，不是抓戰犯；點到的人給即時教學。
- **量測改善**：看回報率（上升是好事）與重複受害率，不只點擊率。
- **對象分眾**：高風險角色（財務、IT、高管）加強。

## 安全文化 / Culture

- 讓回報可疑**無懲罰、低摩擦**（一鍵回報）。
- 把安全嵌進流程（預設安全），而非靠人記住。
- 高層以身作則與資源投入。

## 工具 / Tools

| 工具 | 用途 | 連結 |
|---|---|---|
| **GoPhish** | 釣魚演練（授權內，見 initial-access.md） | [github](https://github.com/gophish/gophish) |
| 密碼管理器 | Bitwarden/KeePassXC | [keepassxc](https://keepassxc.org/) |
| passkey / FIDO2 | 防釣魚 MFA | — |

## 深入 / Go deeper

- [SANS Security Awareness](https://www.sans.org/security-awareness-training/)
- [NIST Phish Scale](https://www.nist.gov/itl/applied-cybersecurity/nist-phish-scale)
