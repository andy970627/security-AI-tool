# OSINT / 公開來源情報蒐集

> **只蒐集公開資訊，不登入、不探測、不嘗試存取目標系統。** 被動蒐集合法，主動探測需授權。見 [`../DISCLAIMER.md`](../DISCLAIMER.md)。流程見 [`../sop/osint-sop.md`](../sop/osint-sop.md)。

OSINT（Open-Source Intelligence，公開來源情報）＝從公開管道蒐集目標資訊，是每次engagement的第一階段，也是 CTF misc 的常見主題。便宜、低風險、價值高。

## 工具 / Tools

| 工具 | 用途 | 連結 |
|---|---|---|
| **recon-ng** | 模組化 OSINT 框架 | [github](https://github.com/lanmaster53/recon-ng) |
| **theHarvester** | email/子網域/主機蒐集 | [github](https://github.com/laramies/theHarvester) |
| **SpiderFoot** | 自動化 OSINT 關聯 | [github](https://github.com/smicallef/spiderfoot) |
| **Maltego** | 關係圖化分析 | [site](https://www.maltego.com/) |
| **Sherlock** | 跨平台使用者名稱搜尋 | [github](https://github.com/sherlock-project/sherlock) |
| **Shodan** | 連網裝置/服務搜尋引擎 | [site](https://www.shodan.io/) |
| **Censys** | 網際網路資產搜尋 | [search](https://search.censys.io/) · [platform](https://platform.censys.io/) |
| **GHDB（Google Hacking DB）** | 進階搜尋語法找外洩 | [exploit-db](https://www.exploit-db.com/google-hacking-database) |
| **OSINT Framework** | OSINT 工具分類導覽 | [site](https://osintframework.com/) |

> Censys 介面近期遷移，`search.censys.io` 為舊、`platform.censys.io` 為新，依帳號而定。

## 分類 / Categories

| 類別 | 找什麼 | 工具 |
|---|---|---|
| 網域/基礎設施 | 子網域、DNS、憑證透明度 | theHarvester、crt.sh、amass |
| 人員 | email、社群、職稱 | theHarvester、Sherlock、LinkedIn |
| 暴露資產 | 對外服務、裝置、面板 | Shodan、Censys |
| 外洩/文件 | 設定、憑證、metadata | GHDB、公開儲存桶 |
| 程式碼 | 外洩金鑰、內部路徑 | GitHub 搜尋 |

> 本庫原本散在 [`../ctf/misc.md`](../ctf/misc.md)、紅隊 recon、[`../sop/pentest-methodology.md`](../sop/pentest-methodology.md) 的 OSINT 片段，以本檔為主索引。

## SOP

```
1. 網域/基礎設施：theHarvester + amass 列子網域，crt.sh 看憑證透明度
2. 人員/email：theHarvester、Sherlock，推敲 email 命名規則（給噴灑/釣魚情資）
3. 暴露資產：Shodan/Censys 查目標組織的對外服務（只看、不連）
4. 外洩：GHDB dork、GitHub 搜內部關鍵字、公開儲存桶
5. 關聯整理：SpiderFoot/Maltego 把線索串成圖，標記攻擊面
```

## 實驗室走查 / Lab walkthrough

- 對**你自己擁有的網域**做一次完整被動蒐集，看看對外洩漏了多少（子網域、email、暴露服務、GitHub 內容）。
- 練法：theHarvester 跑自家網域 → Shodan 查自家對外 IP → GitHub 搜自己組織名＋`password`/`api_key`，體會攻擊者開局能拿到什麼，並據此收斂暴露面。
- CTF：TryHackMe「OhSINT」「Sakura Room」、各 OSINT 解謎挑戰。

## 深入 / Go deeper

- [OSINT Framework](https://osintframework.com/)
- [IntelTechniques（Michael Bazzell）](https://inteltechniques.com/)

## 深化：SOCMINT / 地理定位 / 影像鑑識 / Deepening

> 進階 OSINT 技法。被動蒐集公開資訊合法，但注意個資與平台條款（見 [`../compliance/taiwan-law.md`](../compliance/taiwan-law.md)、[`../compliance/privacy-engineering.md`](../compliance/privacy-engineering.md)）。

| 面向 | 技法 | 工具 |
|---|---|---|
| **SOCMINT**（社群情報） | 跨平台帳號關聯、貼文時序/語言分析、網絡圖 | Sherlock、Maltego、社群 API |
| **地理定位 Geolocation** | 由照片背景（招牌/建築/植被/陰影）反推地點 | 影像反搜、街景比對、太陽方位 |
| **影像/影片鑑識** | EXIF、竄改/AI 生成偵測、反搜找原始出處 | ExifTool、反向圖搜、FotoForensics |
| **自我曝險** | 對自己做一次，看攻擊者開局能拿到什麼（接 [`opsec.md`](opsec.md)） | 全套被動蒐集 |

```
地理定位思路（練習/調查）：
1. 拆解影像可見線索：文字(語言/招牌)、交通(車牌/標誌)、自然(植被/地形)
2. 比對：影像反搜、地圖/街景、已知地標資料庫
3. 驗證：用陰影方位推緯度/時間、交叉多個線索收斂
```

> 練習管道：**GeoGuessr**（地理定位）、Trace Labs（OSINT CTF，尋人公益）、各 OSINT 挑戰。
