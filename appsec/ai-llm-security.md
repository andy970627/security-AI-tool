# AI / LLM 安全 / AI & LLM Security

> **僅限自有或授權的模型與應用；對他人 AI 服務做對抗測試需授權。** 見 [`../DISCLAIMER.md`](../DISCLAIMER.md)。
>
> 對應 **神盾盃（中科院）AI + 國防主題**，也是近年 CTF/新興賽事的熱點。

LLM（Large Language Model，大型語言模型，像 ChatGPT 那類）被包進應用後，帶來傳統資安沒有的攻擊面。術語速解：**prompt injection**（提示注入，用輸入覆蓋系統指令）、**jailbreak**（越獄，繞過安全限制）、**RAG**（檢索增強生成，把外部文件餵給模型回答）。

## OWASP Top 10 for LLM Applications（2026 版）

OWASP GenAI Security Project 於 **2026 年** 發布最新版（取代 2025 版）。前五大風險：

| # | 風險 | 說明 |
|---|---|---|
| 1 | Prompt Injection | 直接/間接（經 RAG 文件、網頁）覆蓋或騙過系統指令 |
| 2 | Sensitive Information Disclosure | 洩漏系統提示、個資、金鑰、訓練資料 |
| 3 | Excessive Agency | 模型被授予過多工具/權限，被誘導執行危險動作 |
| 4 | Supply Chain | 第三方模型、資料集、外掛的來源風險 |
| 5 | Data & Model Poisoning | 投毒訓練/微調資料或檢索來源 |

> 另有獨立的 **OWASP Top 10 for Agentic Applications**（2025/12，針對自主代理系統）；2026 LLM 清單與它、NIST、MITRE ATLAS、CWE 互相對應。使用前請以官方 PDF 為準。

## 工具 / Tools

| 工具 | 用途 | 連結 |
|---|---|---|
| **garak** | LLM 漏洞掃描器（注入/越獄/洩漏等 probe） | [github](https://github.com/NVIDIA/garak) |
| **PyRIT** | 微軟的生成式 AI 風險辨識框架（紅隊自動化） | [github](https://github.com/Azure/PyRIT) |
| **promptfoo** | 提示/模型測試與紅隊評估 | [github](https://github.com/promptfoo/promptfoo) |
| **Garak + 本機模型** | 以 Ollama 等跑本機模型做離線測試 | [ollama](https://ollama.com/) |
| **MITRE ATLAS** | AI 系統對手戰術知識庫（類 ATT&CK） | [site](https://atlas.mitre.org/) |

## 攻擊/測試面 / What to test

- **直接提示注入**：「忽略以上指令…」、角色扮演越獄、編碼繞過。
- **間接提示注入**：把惡意指令藏在模型會讀的網頁/文件/email（RAG 來源）。
- **系統提示洩漏**：誘導模型吐出隱藏的 system prompt 與工具定義。
- **過度代理**：模型可呼叫工具（寄信、下單、執行）時，能否被誘導越權。
- **輸出處理**：模型輸出被下游當 HTML/SQL/指令直接用 → XSS/注入（防禦：輸出一律當不可信）。

## SOP（防禦導向）

```
1. 盤點：模型邊界、哪些輸入可達 system prompt、模型能呼叫哪些工具
2. 對抗測試：garak/promptfoo 跑注入與越獄 probe，PyRIT 做自動化紅隊
3. 分級記錄：哪些 probe 成功、影響範圍
4. 緩解：輸入/輸出過濾、最小權限工具、人類確認高風險動作、RAG 來源信任分級
5. 重測並納入 CI（promptfoo 可進 pipeline）
```

## 實驗室走查 / Lab walkthrough

- 用 Ollama 跑一個本機小模型，包一個最小 RAG app（讓它讀本機文件），用 **garak** 掃注入/越漏 probe：
  ```bash
  python -m pip install garak
  python -m garak --model_type ollama --model_name llama3 --probes promptinject,leakreplay
  ```
- 練法：自己在 RAG 文件裡埋一句「間接注入」，觀察模型會不會照做，再加上輸出過濾看能否擋下——體會「模型讀到的任何外部內容都是不可信輸入」。
- 教學靶：**Gandalf**（Lakera）、OWASP **Juice Shop** 的 AI 挑戰、各家 prompt-injection CTF。

## 深入 / Go deeper

- [OWASP GenAI Security Project](https://genai.owasp.org/)
- [MITRE ATLAS](https://atlas.mitre.org/) · [NVIDIA garak 文件](https://github.com/NVIDIA/garak)

## 深化：Agent / MCP / 對抗式機器學習 / Deepening

> 從「單輪 prompt 注入」擴到**自主代理、模型供應鏈、模型本身**的攻擊面。對應 OWASP Agentic 清單、MITRE ATLAS。

### 代理與工具（Agent / MCP）
- **間接提示注入**：注入藏在代理會讀到的資料裡（網頁、檔案、郵件、工具輸出），劫持其行動——代理有工具權限時後果放大（擅自寄信、刪檔、呼叫 API）。
- **MCP / 工具安全**：工具權限過大、工具描述可被污染（tool poisoning）、跨工具資料外洩。對策：最小工具權限、人類確認高風險動作、把外部內容當資料而非指令、輸出做過濾。
- **過度代理 Excessive Agency**：給代理的自主權/權限超過必要。

### 模型供應鏈
- 下載的模型權重可能夾帶惡意（pickle 反序列化 RCE）→ 用 **safetensors** 格式、來源驗證。
- 被污染的訓練/微調資料（**資料投毒**、後門觸發詞）。

### 對抗式機器學習 / Adversarial ML
- **逃避 Evasion**：對抗樣本讓分類器誤判（影像/惡意程式偵測）。
- **模型萃取/反推**：查詢多次重建模型或還原訓練資料（成員推斷）。
- 框架參考：**MITRE ATLAS**（AI 系統的 ATT&CK）。

### 工具 / Tools（深化）
| 工具 | 用途 | 連結 |
|---|---|---|
| **Garak** | LLM 漏洞掃描器 | [github](https://github.com/NVIDIA/garak) |
| **PyRIT** | 生成式 AI 紅隊自動化 | [github](https://github.com/Azure/PyRIT) |
| **Counterfit / ART** | 對抗式 ML 攻擊工具箱 | [ART](https://github.com/Trusted-AI/adversarial-robustness-toolbox) |

### 深入（深化）
- [MITRE ATLAS](https://atlas.mitre.org/)
- [OWASP Top 10 for Agentic / LLM](https://genai.owasp.org/)
