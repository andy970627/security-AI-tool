# 10 弱金鑰 JWT：SOP 與出題設計（有雷）

## 解題 SOP
1. **拿 token**：`curl -i http://127.0.0.1:8010/login` → `Set-Cookie: session=eyJ...`。
2. **解讀**：base64url 解前兩段 → `{"alg":"HS256"}`、`{"user":"guest","role":"user",...}`。
3. **先試便宜的招**：`alg: none`、刪掉簽章 → 本題都擋了（回 401）。這一步要做，但做完就換方向。
4. **離線爆破金鑰**（不打伺服器，不會被鎖）：
   ```bash
   hashcat -a 0 -m 16500 token.txt wordlist.txt
   ```
   或 Python：對每個 `w` 算 `base64url(HMAC_SHA256(w, header + "." + payload))` 是否等於簽章（見 `solve.py`）。
5. **偽造**：payload 改成 `"role":"admin"`，用破出的金鑰重簽，Cookie 換上新 token 打 `/admin` → flag。
6. 工具：[hashcat](https://hashcat.net/hashcat/)（mode 16500 = JWT）、Burp 的 JWT Editor 擴充、[jwt_tool](https://github.com/ticarpi/jwt_tool)。

## 出題設計說明
- **考的技能**：JWT 結構、HMAC 對稱簽章的本質（知道金鑰就能簽任何東西）、離線爆破 vs 線上爆破。
- **手法來源**：PortSwigger Web Security Academy 的 JWT 系列（弱簽章金鑰、`alg:none`、`jwk`/`kid` 注入、演算法混淆）。PortSwigger 把每個 lab 分 Apprentice／Practitioner／Expert 三級，每個 lab 只考一個點；本題刻意擋掉 `alg:none`，讓考點只剩「弱金鑰」，玩家試錯時會得到明確回饋（401 vs 403）。
- **設計重點**：字典裡混 2000 個隨機字串，逼玩家寫自動化而不是手動猜；金鑰一定在字典裡（不要考「猜字典」）；伺服器機密放 `.server.json`，不在網站可讀範圍。
- **難度旋鈕**：改考 `alg:none`（L2）、`kid` 路徑穿越指到 `/dev/null`（L3）、RS256→HS256 演算法混淆（用公鑰當 HMAC 金鑰，L4）、`jku` 指向攻擊者主機（L4，需提供同網段主機，因為題目不能連外）。
- **防禦對照**：HS256 金鑰至少 256 位元隨機值（RFC 7518 §3.2 要求金鑰長度不小於雜湊輸出）；伺服器端固定允許的演算法，不信任 header 的 `alg`。
