# 03 看原始碼：SOP 與出題設計（有雷）

## 解題 SOP
1. **看 HTML 原始碼**：`curl -s http://127.0.0.1:8003/` → HTML 註解裡有第 1 段，並提示第 2 段在樣式表。
2. **追外部資源**：原始碼裡 `<link href="style.css">` → `curl -s .../style.css` → CSS 註解有第 2 段。
3. **查 robots.txt**：`curl -s .../robots.txt` → `Disallow: /staff-only-xxxx/`。robots.txt 是「請爬蟲不要來」，不是存取控制，反而洩漏了路徑。
4. 打開那個路徑拿第 3 段。三段接起來。
5. 實戰習慣：Burp Suite 的 Site map 或瀏覽器 DevTools 的 Network／Sources 分頁一次看全部資源。

## 出題設計說明
- **考的技能**：Web 偵查第一步：原始碼、靜態資源、robots.txt、註解洩漏（OWASP WSTG-INFO-05「檢查網頁內容是否洩漏資訊」）。
- **手法來源**：picoCTF Web 入門題（Insp3ct0r 把 flag 拆在 HTML/CSS/JS；where are the robots 考 robots.txt）。
- **設計重點**：關掉目錄列表（否則一眼看到隱藏資料夾）；隱藏路徑每實例隨機，不能靠記答案；`.answer` 放在網站根目錄之外，避免路徑穿越拿到答案（picoCTF dev-advice 特別提醒 web 題要防 directory traversal 讀 flag）。
- **難度旋鈕**：再加 JS 檔（混淆過）、`.git/` 洩漏（升 L2：要用 git-dumper 還原）、`sitemap.xml`、HTTP 回應標頭藏線索。
- **防禦對照**：上線前移除註解與除錯資訊；robots.txt 不放敏感路徑；敏感頁面靠驗證授權，不靠「沒人知道網址」。
