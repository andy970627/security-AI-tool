# 負責任揭露 / Responsible Disclosure

你說想「找出沒修補的漏洞、提醒對方更新」——正確且合法的做法叫**負責任揭露（responsible / coordinated disclosure）**：**私下**通報、給對方合理時間修補，再視情況公開。關鍵是**不自己去掃不屬於你的系統**。

## 大原則 / Principles

1. **不要主動掃描/入侵第三方系統**。就算只是想「證明有洞」，未經授權在台灣仍可能觸犯《刑法》第 358–360 條（見 [`../DISCLAIMER.md`](../DISCLAIMER.md)）。
2. **最小化驗證**：若你是在合法情境（自己是使用者、或授權測試）偶然發現，確認存在即可，**不要擴大、不要讀取他人資料、不要破壞**。
3. **私下、及時通報**，別先公開。
4. **給修補時間**（業界常見 90 天），協調後再公開。

## 在台灣怎麼通報 / How (Taiwan)

| 管道 | 適用 |
|---|---|
| **[TWCERT/CC](https://www.twcert.org.tw/)** | 台灣的漏洞協調中心，可代為通報廠商、分派 **TVN/CVE** 編號 |
| **廠商官方管道** | 看對方網站的 `security.txt`、`/security`、資安信箱、SRC |
| **政府/公務機關** | 透過主管機關或 TWCERT/CC，勿自行測試政府系統 |
| **國際 CERT** | 跨國產品可找對應 CERT/CC 或 [CISA](https://www.cisa.gov/) |

## 通報內容 / What to include

- 受影響的產品/版本/網址（你**合法**知道的範圍）。
- 漏洞類型與影響。
- **最小**重現步驟（足以讓對方確認，不含攻擊性操作）。
- 你的聯絡方式；是否願意協助驗證修補。

## Bug Bounty（授權的找洞）

想「合法地去找別人的洞」，正解是參加**漏洞獎勵計畫**——那是廠商**事先授權**你測試：

- [HackerOne](https://www.hackerone.com/) · [Bugcrowd](https://www.bugcrowd.com/) · 各公司自建 SRC。
- **務必讀該計畫的 scope 與規則**，只測授權範圍。

## 不要做 / Don't

- ❌ 掃描/入侵沒授權的系統（即使「出於好意」）。
- ❌ 公開 0-day、威脅對方、要求贖金（可能構成恐嚇/勒索）。
- ❌ 下載、留存、散布對方資料。

## 深入 / Go deeper

- [TWCERT/CC 漏洞通報](https://www.twcert.org.tw/) · [ISO/IEC 29147（弱點揭露）](https://www.iso.org/standard/72311.html) · [disclose.io](https://disclose.io/)
