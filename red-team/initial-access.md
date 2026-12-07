# 初始入侵 / Initial Access（社交工程與釣魚）

> **僅限書面授權的紅隊/釣魚演練與自建靶。** 對真人未授權釣魚在多數法域屬違法（台灣可涉刑法妨害電腦使用罪章、詐欺）。見 [`../DISCLAIMER.md`](../DISCLAIMER.md)。本頁同時給**藍隊偵測指標**。對應 ATT&CK 戰術 **TA0001 Initial Access**。

初始入侵＝從「外部」拿到第一個立足點。現代入侵最常見的破口不是漏洞，而是**人**：釣魚、憑證竊取、MFA 疲勞。

## 手法 / Techniques（ATT&CK 對應）

| 手法 | ATT&CK | 說明 |
|---|---|---|
| 釣魚連結/附件 | T1566 | 誘導點擊、開巨集、輸入憑證 |
| AiTM 中間人釣魚 | T1557 | 反向代理即時轉發，連 session cookie 一起偷，**繞過 MFA**（主流） |
| 魚叉式釣魚 | T1566.001 | 針對特定人，用 OSINT 客製 |
| MFA 疲勞/轟炸 | T1621 | 連續推播騙使用者按同意 |
| 對外服務漏洞 | T1190 | VPN/郵件/Web 設備已知 CVE |
| 有效帳號 | T1078 | 外洩/噴灑來的憑證直接登入 |

> **AiTM（Adversary-in-the-Middle）** 是目前繞過 MFA 的主流：釣魚站當反向代理，使用者在「真」登入頁完成 MFA，攻擊者側錄下 session cookie，即可重放登入。FIDO2/passkey、憑證綁定、條件式存取（受管裝置）是主要防線。

## 工具 / Tools（授權演練）

| 工具 | 用途 | 連結 |
|---|---|---|
| **GoPhish** | 開源釣魚演練平台（寄信、落地頁、追點擊） | [github](https://github.com/gophish/gophish) |
| **Evilginx** | AiTM 反向代理框架（研究 MFA 繞過原理） | [github](https://github.com/kgretzky/evilginx2) |
| **SET**（Social-Engineer Toolkit） | 社交工程攻擊模擬 | [github](https://github.com/trustedsec/social-engineer-toolkit) |
| **King Phisher** | 釣魚活動模擬 | [github](https://github.com/rsmusllp/king-phisher) |

> Evilginx 等 AiTM 工具僅用於**理解防線與授權演練**；本庫不提供攻擊實作配方，重點在偵測與防禦。

## 藍隊偵測 / Detection

- 新裝置/不可能旅行的登入、session cookie 在異地重放。
- 郵件：SPF/DKIM/DMARC 失敗、相似網域（typosquatting）、新註冊網域連結。
- 條件式存取政策觸發、MFA 推播異常密集（疲勞攻擊）。
- 郵件安全閘道＋URL 重寫沙箱；使用者回報按鈕。

## 防禦 / Defense

- **防釣魚 MFA**：FIDO2/passkey（抗 AiTM）取代 OTP/推播。
- 條件式存取綁受管/合規裝置；session 有效期縮短。
- 持續的釣魚演練＋資安意識訓練（人是最後一道）。

## 深入 / Go deeper

- [MITRE ATT&CK — Initial Access](https://attack.mitre.org/tactics/TA0001/)
- [CISA — Phishing Guidance](https://www.cisa.gov/resources-tools/resources/phishing-guidance-stopping-attack-cycle-phase-one)
