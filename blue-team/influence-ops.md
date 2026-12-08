# 資訊操作與認知作戰分析 / Influence Operations & FIMI

> 防禦/分析導向，對台灣尤其相關。見 [`../DISCLAIMER.md`](../DISCLAIMER.md)。**本頁談如何辨識與分析，不教如何進行操弄。**

資訊操作（influence operations）／**FIMI**（Foreign Information Manipulation and Interference，外國資訊操弄與干預）用假訊息、協同假帳號、偽冒媒體影響輿論。對台灣是持續的威脅，屬廣義資安（認知域）。

## 手法 / Techniques

| 手法 | 說明 |
|---|---|
| **協同性不實行為 CIB** | 大量假帳號協同放大特定訊息 |
| **假冒 / 仿冒** | 偽冒媒體、官員、品牌散布內容 |
| **內容操弄** | 斷章取義、deepfake、AI 生成文/圖/影 |
| **洗白/放大** | 從邊緣平台養到主流、買觸及 |
| **駭客+洩密+敘事** | 入侵取得資料後選擇性外洩配合敘事（hack-and-leak） |

## 分析框架 / Analysis frameworks

| 框架 | 用途 |
|---|---|
| **DISARM** | 類 ATT&CK 的資訊操作 TTP 框架 |
| **ABCDE** | Actor-Behaviour-Content-Degree-Effect 拆解 |
| **SPICE / 四象限** | 來源、平台、意圖、內容分析 |

## 分析 SOP（觀測/研究）

```
1. 蒐集：可疑帳號/內容/網域（OSINT，見 ../tools/osint.md）
2. 行為分析：帳號建立時間、發文節律、協同模式（CIB 指標）
3. 內容溯源：圖片反搜、deepfake 偵測、首發與擴散路徑
4. 歸因（謹慎）：基礎設施/語言/時區關聯（見 ../tools/opsec.md 的關聯手法）
5. 對應 DISARM TTP，產出可分享的分析
```

## 工具 / Tools

| 工具 | 用途 | 連結 |
|---|---|---|
| **DISARM Framework** | 資訊操作 TTP | [github](https://github.com/DISARMFoundation/DISARMframeworks) |
| 圖片反搜 / 影像鑑識 | 溯源、偽造偵測 | — |
| **OpenCTI** | 情資平台（可納入 FIMI） | [github](https://github.com/OpenCTI-Platform/opencti) |

## 深入 / Go deeper

- [DISARM Foundation](https://www.disarm.foundation/)
- [EEAS FIMI Threat Reports](https://www.eeas.europa.eu/)
