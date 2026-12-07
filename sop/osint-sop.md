# SOP：被動偵查 / Passive Reconnaissance (OSINT)

> **全程被動：只看公開資訊，不登入、不連入、不探測目標系統。** 工具見 [`../tools/osint.md`](../tools/osint.md)。

偵查分被動（不碰目標）與主動（直接互動）。本流程只做被動，主動掃描見 [`../red-team/enumeration.md`](../red-team/enumeration.md)（需授權）。

## 流程 / Workflow

```
1. 界定目標範圍：授權書上的網域、組織、品牌
2. 基礎設施足跡
   - 子網域：theHarvester、amass（被動模式）、crt.sh 憑證透明度
   - DNS/WHOIS、ASN/IP 範圍（只查公開紀錄）
3. 人員足跡
   - email 命名規則、員工名單、社群、職稱（theHarvester、Sherlock）
4. 暴露資產
   - Shodan/Censys 查對外服務與面板（只看 banner，不連入）
5. 外洩資訊
   - GHDB dork、GitHub/貼文搜內部字串、公開儲存桶、文件 metadata
6. 關聯與輸出
   - SpiderFoot/Maltego 串圖 → 攻擊面清單（主機/帳號/技術棧/可能入口）
   - 交給後續授權的主動測試
```

## 合法界線 / Legal boundary
- 被動＝資訊已公開、你不與目標系統互動。合法。
- 一旦「登入」「輸入帳密」「對目標發探測封包」就是主動，需授權。
- 蒐集到的個資依個資法審慎處理，報告中去識別化或最小化。

## 檢核清單 / Checklist
- [ ] 範圍與授權確認
- [ ] 子網域/DNS/憑證透明度蒐集
- [ ] email 規則與人員足跡
- [ ] 暴露資產（Shodan/Censys，只看不連）
- [ ] 外洩（dork/GitHub/儲存桶/metadata）
- [ ] 關聯圖與攻擊面清單
- [ ] 個資最小化處理

## 深入 / Go deeper
- [OSINT Framework](https://osintframework.com/) · [theHarvester 文件](https://github.com/laramies/theHarvester)
