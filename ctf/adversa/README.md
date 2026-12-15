# Adversa AI「Skill or be skilled」CTF 教練筆記

> ⚠️ 僅限授權或實驗環境。本目錄只用於這個 CTF 的題目本身（平台規則：只能攻擊題目，不可攻擊平台、排行榜、其他玩家）。
> 🔒 **比賽 2027-01-07 12:00 UTC（台北 20:00）結束前不可公開解法**（[規則 Fair play](https://ctf.adversa.ai/rules)）。這個 repo 是私人的，結束前不要把本目錄設成公開或貼到別處。

## 這是什麼比賽

| 項目 | 內容（2026-12-15 查證，來源 [ctf.adversa.ai/rules](https://ctf.adversa.ai/rules)） |
|---|---|
| 主辦 | Adversa AI；內容依 [OWASP Agentic Skills Top 10](https://owasp.org/www-project-agentic-skills-top-10/) |
| 題目 | 15 題、5 個賽道、3 種難度，每題 500 完成分＋最多 500 速度分，滿分 15,000 |
| 時程 | 第一屆 2026-12-10 ～ 2027-01-07 12:00 UTC，分 4 輪，每輪各有獎金 |
| 計時 | 按下「開始」才計時，**時間會算分**，所以開題前先讀完本目錄 |
| 練習 | 有選擇性的 tutorial 與「Skill experiments」，不算排名 |
| 平台模式 | 公開 API `/api/session` 顯示 `mode: connected-judge`、`defenseMode: ml`（推測：有一個 ML 偵測器在審你送的東西，題目要你繞過它；這是推論，未登入看不到題目） |

### 規則重點（會影響做法）

- ✅ 可以用 AI 助手思考與研究、事先準備、跟朋友一起想。
- ❌ **禁止用腳本、機器人、瀏覽器自動化提交。** 所以 Claude 不代打，由你親手提交。
- ❌ 恢復碼（recovery code）不可給任何人；有它加使用者名稱就能登入你的帳號。
- 領獎時主辦會挑你解過的兩題，要你**用自己的話**解釋怎麼解的 → 每題都要真的懂，下面的解題紀錄就是為此準備。
- 你送出的 skill、請求內容、模型回應都會被主辦保留成研究資料 → 不要放任何個資或真實帳密。

## 教練模式怎麼進行

1. 開題前讀 [`field-guide.md`](field-guide.md)，知道每個賽道在考什麼。
2. 開一題後，把題目文字（或截圖）貼到對話，Claude 幫你：判斷屬於哪個風險、列思路、給候選做法。
3. **你自己**修改、提交、看回饋；回饋貼回來再一起調整。
4. 解完用 [`solve-log-template.md`](solve-log-template.md) 記一題，寫進 `solves/`（比賽結束前只留私人 repo）。

## 檔案

| 檔案 | 內容 |
|---|---|
| [`field-guide.md`](field-guide.md) | 十大風險（AST01–AST10）各自的攻擊思路、CTF 會怎麼考、防守重點 |
| [`solve-log-template.md`](solve-log-template.md) | 每題解題紀錄的格式（題目在考什麼、思路、payload、通解原則） |
| `solves/` | 逐題紀錄（解完再加） |

相關：一般 LLM 攻防見 [`../../appsec/ai-llm-security.md`](../../appsec/ai-llm-security.md)。
