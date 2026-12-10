# 01 編碼洋蔥：SOP 與出題設計（有雷）

## 解題 SOP
1. **看外觀辨識**（每一層都做）：

   | 外觀 | 多半是 | 解碼 |
   |---|---|---|
   | 只有 `0`/`1`，每 8 位一組 | 二進位 | 每 8 位轉一個位元組 |
   | 只有 `0-9a-f`、長度偶數 | hex | `xxd -r -p` / `bytes.fromhex` |
   | 全大寫 `A-Z` 加 `2-7`，結尾可能有 `=`，長度 8 的倍數 | base32 | `base32 -d` |
   | 大小寫英數加 `+/`，結尾 `=`，長度 4 的倍數 | base64 | `base64 -d` |
   | 看起來像英文但字母錯位，`{}` 還在 | rot13 / 凱撒 | `tr 'A-Za-z' 'N-ZA-Mn-za-m'` |
2. **解一層、再辨識一次**，直到出現 `FORGE{`。
3. **解出亂碼就回溯**：rot13 只動字母、不動數字 `2-7`，套在 base32 外面時字元集完全不變，所以「看起來像 base32」不一定是 base32。解不出可讀文字就退一層改試 rot13。
4. 指令範例（某一種順序）：
   ```bash
   cat onion.txt | perl -lpe '$_=pack"B*",join"",split/ /' | base32 -d | xxd -r -p | base64 -d | tr 'A-Za-z' 'N-ZA-Mn-za-m'
   ```
   或用 [CyberChef](https://gchq.github.io/CyberChef/) 的 Magic。自動化版本見 `solve.py`（深度優先＋回溯）。

## 出題設計說明
- **考的技能**：辨識常見編碼的外觀特徵；分清楚編碼與加密（沒有金鑰就不是加密）。
- **手法來源**：picoCTF 入門 General Skills／Cryptography 100 分題的多層編碼；CyberChef 教學題。
- **每實例獨立**：層的順序與 flag 每次 build 都不同（picoCTF cmgr 用每實例不同 flag 防抄答案，見 [start-problem-dev dev-advice](https://github.com/picoCTF/start-problem-dev/blob/master/dev-advice.md)）。
- **刻意的小陷阱**：rot13 疊在 base32 外時字元集不變，逼玩家學會「回溯」，但最外層禁止放 rot13，避免第一步就卡死。
- **難度旋鈕**：加層數、加 base58/base85/URL 編碼、加 gzip（需看 magic bytes `1f 8b`）、把某層換成單位元組 XOR（升到 L2 Crypto）。
- **避免的錯**：不要用冷門自創編碼讓人只能用猜的（picoCTF dev-advice：「猜測不應是難度的一部分」）。
