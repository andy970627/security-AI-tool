# 遊戲安全與反作弊 / Game Security & Anti-Cheat

> **僅限自有遊戲/伺服器或授權研究；破解線上遊戲、作弊常違反服務條款與法律。** 見 [`../DISCLAIMER.md`](../DISCLAIMER.md)。逆向基礎見 [`reverse-engineering.md`](reverse-engineering.md)。

遊戲安全是逆向與記憶體操作的實戰練場，也是一門產業（反作弊）。理解作弊手法是為了**設計防線**。

## 作弊手法 / Cheat techniques

| 手法 | 原理 |
|---|---|
| **記憶體修改** | 改血量/金錢/座標（Cheat Engine 類） |
| **外部/內部掛** | 讀寫遊戲行程記憶體、注入 DLL |
| **封包操縱** | 改/重放網路封包（見 [`network-packet.md`](network-packet.md)） |
| **aimbot/wallhack** | 讀遊戲狀態取得不該有的資訊 |
| **伺服器信任過度** | 用戶端說了算（本該由伺服器驗證） |

## 反作弊 / Anti-cheat

| 面向 | 做法 |
|---|---|
| **伺服器權威** | 關鍵邏輯與驗證在伺服器，用戶端不可信（最根本） |
| **完整性檢查** | 偵測記憶體竄改、DLL 注入、已知作弊簽章 |
| **核心級反作弊** | 驅動層監控（EAC、BattlEye；隱私/穩定爭議） |
| **行為偵測** | 統計/ML 找異常（命中率、反應時間） |
| **混淆/反調試** | 提高逆向成本（不是防線本身） |

## 研究 SOP（自有遊戲）

```
1. 逆向：對自有/單機遊戲用 Ghidra/x64dbg 看狀態如何存在記憶體
2. 記憶體：Cheat Engine 練習找數值、理解結構
3. 網路：看封包是否用戶端權威（可改）→ 設計上的漏洞
4. 防禦設計：把可作弊點移到伺服器驗證、加完整性與行為偵測
```

## 工具 / Tools

| 工具 | 用途 | 連結 |
|---|---|---|
| **Cheat Engine** | 記憶體掃描/修改（學習記憶體結構） | [cheatengine.org](https://www.cheatengine.org/) |
| **Ghidra / x64dbg** | 逆向與動態除錯 | [ghidra](https://ghidra-sre.org/) |
| **Frida** | 執行期 hook（見 [`../appsec/mobile.md`](../appsec/mobile.md)） | [frida.re](https://frida.re/) |

## 深入 / Go deeper

- [Guided Hacking（學習社群）](https://guidedhacking.com/)
- 伺服器權威設計：Valve《Source Multiplayer Networking》
