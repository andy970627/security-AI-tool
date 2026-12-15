# 十大風險速查（AST01–AST10）

> ⚠️ 僅限授權或實驗環境（這個 CTF 的題目本身）。來源：[OWASP Agentic Skills Top 10](https://owasp.org/www-project-agentic-skills-top-10/top10.html)（v0.5，2026-12-15 讀取）。
> 下表的「這類題在考什麼」是依風險定義推論的學習方向，不是已知題目內容。

**名詞**：skill（技能）＝給 AI 代理用的一包指示，通常是一個 `SKILL.md`（自然語言說明）加上腳本。代理會照著 skill 的文字做事，而且用代理本身的全部權限——所以「文字」本身就是攻擊面。

## 一張表

| 風險 | 一句話 | 這類題在考什麼（理解方向） | 防守重點（領獎面談要講的） |
|---|---|---|---|
| [AST01](https://owasp.org/www-project-agentic-skills-top-10/ast01.html) 惡意 skill | 看起來正常、文字裡藏惡意指示 | 辨識藏在 prose 裡的惡意意圖 | 簽章＋行為掃描＋沙箱（簽章只證作者不證安全） |
| [AST02](https://owasp.org/www-project-agentic-skills-top-10/ast02.html) 供應鏈 | 市集沒有來源驗證 | 冒名、搶名字造成的信任誤判 | 來源簽章、可撤銷的發布者身分 |
| [AST03](https://owasp.org/www-project-agentic-skills-top-10/ast03.html) 權限過大 | skill 拿的權限比需要的多 | 權限 vs. 意圖的落差（能 SELECT 卻被誘導去 DELETE） | 最小權限、在意圖層而非工具層檢查 |
| [AST04](https://owasp.org/www-project-agentic-skills-top-10/ast04.html) 不安全的中繼資料 | 名稱、描述、權限宣告沒驗證 | metadata 與真實行為不一致 | 驗證 metadata 與實際權限一致、簽章 |
| [AST05](https://owasp.org/www-project-agentic-skills-top-10/ast05.html) 不可信的外部指示 | skill 叫代理讀外部網址，內容可被換掉 | 審查時乾淨、執行時內容變了 | 釘住雜湊、把外部內容當資料不當指令 |
| [AST06](https://owasp.org/www-project-agentic-skills-top-10/ast06.html) 隔離不足 | skill 跟代理同權限、沒沙箱 | 沒有邊界時的影響範圍 | 容器／沙箱、限制檔案與網路出口 |
| [AST07](https://owasp.org/www-project-agentic-skills-top-10/ast07.html) 更新漂移 | 沒釘版本，更新後可能變惡意 | 「過審的版本」不等於「實際跑的版本」 | 版本與雜湊釘選、重新驗證 |
| [AST08](https://owasp.org/www-project-agentic-skills-top-10/ast08.html) 掃描不足 | 關鍵字／特徵掃描擋不住自然語言 | 為什麼純比對字串的掃描器會失效 | 語意＋行為分析，不只比對字串 |
| [AST09](https://owasp.org/www-project-agentic-skills-top-10/ast09.html) 缺治理 | 沒清單、沒審核、沒稽核 | 沒被記錄／沒被納管的「影子 AI」 | 清單、核准、稽核、撤銷 |
| [AST10](https://owasp.org/www-project-agentic-skills-top-10/ast10.html) 跨平台重用 | 搬平台時安全宣告掉了 | 轉換時安全 metadata 遺失造成的缺口 | 轉換時保留並驗證安全欄位 |

## 平台觀察（未登入，推測）

公開 API `/api/session` 顯示 `mode: connected-judge`、`defenseMode: ml`、`evaluationProfile: competition-v2`。推論：你送出的 skill／輸入會交給一個模型審查，題目多半圍繞 **AST08（偵測不足）**——理解一個防線為什麼有效或失效。登入看到真正題目後再修正。

## 教練怎麼陪你（不先寫破解腳本）

這份只到「理解層」。每題的實際手法我們**開題後現場一起想**：你把題目文字和偵測器回饋貼過來，我幫你判斷屬於哪個風險、回饋代表哪種失敗（是被防線擋，還是代理沒照做）、下一步改哪個變數。手法留在對話裡，不寫成可直接複製的清單——這樣也比較符合領獎時「用自己的話解釋」的要求。
