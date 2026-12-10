# 08 Shell 迷宮：SOP 與出題設計（有雷）

## 解題 SOP
1. **檔名是 `-`**：`cat ./-` 或 `cat < -`。（`-` 單獨出現時多數指令視為 stdin。）
2. **隱藏檔＋空白檔名**：`ls -la` 看到 `.backup/`；`cat ".backup/notes for part two.txt"`（或 `notes\ for\ part\ two.txt`）。
3. **多條件篩選**：
   ```bash
   find inhere -type f -size 1033c ! -perm /111 -exec file {} + | grep text
   ```
   - `-size 1033c`：`c` 代表位元組（不加單位是 512 位元組的區塊）。
   - `! -perm /111`：任何人都沒有執行權限。
   - `file … | grep text`：排除大小剛好但內容是二進位的陷阱。
   檔名以 `-` 開頭，讀的時候用 `cat -- "$f"` 或 `cat ./$f`。
4. 三段接起來。`solve.sh` 是同樣流程的腳本版。

## 出題設計說明
- **考的技能**：OverTheWire Bandit 前幾關的核心：特殊檔名、隱藏檔、引號、`find` 多條件、`file`。Bandit 每關只教一個小技巧、下一關的密碼就是這關的答案，是「階梯式」設計的典範（[OverTheWire Bandit](https://overthewire.org/wargames/bandit/)）。
- **出題做法**：本題把 Bandit 1/2/3/5 的技巧收成一題三段；陷阱檔分三種（二進位同大小、文字不同大小、文字同大小但可執行），每種只差一個條件，逼玩家每個條件都要用上。
- **公平性**：陷阱檔裡的假 flag 刻意寫成 `FORGE{not_this_one}`，一看就知道是假的（picoCTF dev-advice：不要出現「長得像正確答案」的紅鯡魚 flag，會造成客服負擔）。
- **難度旋鈕**：改成真的 SSH 關卡（每關一個使用者）；加 owner/group 條件（Bandit 6，需 root 建題）；加 setuid、cron、`sort | uniq -u`、`strings`、`base64`、`tr` 等 Bandit 後續關卡技巧。
