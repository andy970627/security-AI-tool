# 應用程式安全 / Application Security

> **僅限授權測試與自建靶站。** 見 [`../DISCLAIMER.md`](../DISCLAIMER.md)。

超出傳統 Web 的現代攻擊面：**AI/LLM、API、行動 App、DevSecOps、供應鏈、Web3**。CTF 的 Web 題打底，這裡接到實務與新興領域。

| 檔案 | 內容 | 狀態 |
|---|---|---|
| [`ai-llm-security.md`](ai-llm-security.md) | LLM 應用的提示注入、越獄、資料投毒；對應**神盾盃 AI 主題** | ✅ |
| [`api-security.md`](api-security.md) | OWASP API Top 10、REST/GraphQL 測試 | ✅ |
| [`web-advanced-auth.md`](web-advanced-auth.md) | OAuth/OIDC/SAML/JWT、請求走私、快取投毒、原型鏈 | ✅ |
| [`crypto-weaknesses.md`](crypto-weaknesses.md) | 密碼學實作弱點（padding oracle、nonce 重用）＋PQC 遷移 | ✅ |
| [`secure-coding.md`](secure-coding.md) | 安全設計原則、程式碼審查、OWASP ASVS 5.0 | ✅ |
| [`devsecops.md`](devsecops.md) | SAST/DAST/SCA/secrets/IaC 自動化到 CI/CD | ✅ |
| [`mobile.md`](mobile.md) | 行動 App 測試（MASVS、MobSF、Frida） | ✅ |
| [`supply-chain.md`](supply-chain.md) | SBOM、相依混淆、Sigstore 簽章、SLSA | ✅ |
| [`web3.md`](web3.md) | 智能合約安全（Slither、Foundry、Echidna） | ✅ |

威脅建模見 [`../sop/threat-modeling.md`](../sop/threat-modeling.md)；Fuzzing 見 [`../tools/fuzzing.md`](../tools/fuzzing.md)。容器與雲端另見 [`../cloud/`](../cloud/)。
