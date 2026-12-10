# 02 套娃圖片：SOP 與出題設計（有雷）

## 解題 SOP
1. **確認類型**：`file cover.png` → PNG。副檔名可以騙人，magic bytes 不會（PNG 開頭 `89 50 4E 47 0D 0A 1A 0A`）。
2. **看中繼資料**：`exiftool cover.png` 或 `strings cover.png | head` → 看到 `Comment: part1=FORGE{...`（PNG 的 `tEXt` chunk）。
3. **找結尾後的資料**：
   ```bash
   binwalk cover.png              # 會列出 PNG 與後面的 Zip archive
   xxd cover.png | grep -A2 IEND  # IEND 之後還有 50 4B 03 04 (PK..)
   ```
4. **切出 ZIP**：`binwalk -e cover.png` 或 `foremost cover.png`，或直接 `unzip cover.png`（unzip 會從檔尾的中央目錄找回來）。
5. 讀 `secret/part2.txt`，兩段接起來就是 flag。
6. 工具出處：[exiftool](https://exiftool.org/)、[binwalk](https://github.com/ReFirmLabs/binwalk)、[foremost](https://foremost.sourceforge.net/)。

## 出題設計說明
- **考的技能**：檔案格式的 chunk/結構概念、magic bytes、「檔案後面黏東西」的雕刻（carving）。
- **手法來源**：picoCTF Forensics 入門題（中繼資料、黏 ZIP 的套娃題）；真實世界對照：polyglot 檔、惡意程式把 payload 黏在圖檔後面。
- **出題做法**：純 Python 手刻 PNG（每個 chunk 都算 CRC，圖片能正常開啟），比用現成圖片更乾淨、可重現。
- **難度旋鈕**：ZIP 加密碼（升 L2，但不要用「爆破 zip 密碼」當主考點，PPP 出題建議列為壞題型）、多層套娃（ZIP 裡再放圖）、改成藏在 IDAT 的 LSB（升到隱寫，要給明確提示）。
- **避免的錯**：flag 不要只靠肉眼看圖片（色盲、螢幕差異）；確保 `strings` 不會一次吐出完整 flag，否則兩個步驟形同虛設（本題拆成兩半就是為了這個）。
