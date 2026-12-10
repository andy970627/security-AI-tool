# 07 蓋掉身分：SOP 與出題設計（有雷）

## 解題 SOP
1. **讀原始碼找 bug**：`name[32]` 卻 `fgets(acct.name, 64, stdin)` → 最多可多寫 31 位元組。
2. **找要蓋的目標**：`struct account` 中 `role` 緊接在 `name` 之後 → 第 33–36 個位元組就是 `role`。
3. **小端序**：要讓 `role == 0x1337c0de`，記憶體位元組要是 `de c0 37 13`。
4. **送 payload**：
   ```bash
   python3 -c 'import sys,struct; sys.stdout.buffer.write(b"A"*32 + struct.pack("<I",0x1337c0de) + b"\n")' | ./vuln
   ```
   程式會印出 `role = 0x1337c0de` 與 flag。用 pwntools 時是 `p32(0x1337c0de)`。
5. **除錯技巧**：先送 `"A"*32 + "BBBB"`，看 `role = 0x42424242` 確認偏移量正確，再換成目標值。

## 出題設計說明
- **考的技能**：緩衝區大小 vs 讀取長度不一致、記憶體佈局、小端序。這是所有棧溢位的第一步（之後才是蓋返回位址）。
- **手法來源**：picoCTF Binary Exploitation 入門（buffer overflow 0 要「蓋到就給 flag」，1 要蓋返回位址到 win）。
- **出題做法**：用 `struct` 固定欄位相鄰，避免編譯器重排區域變數造成「在我電腦能解、在伺服器不行」；程式把 `role` 印出來當回饋，降低入門門檻。
- **伺服器端注意**（picoCTF dev-advice）：輸入要處理 EOF（`fgets` 回 NULL 就結束）、印完 flag 就結束程序、flag 檔找不到時只說「not found in the current directory」，不要叫玩家聯絡管理員。
- **難度旋鈕**：拿掉 `role` 的回饋輸出；改成蓋返回位址跳 `win()`（L3，需關 PIE 或給 leak）；開 stack canary 再給格式化字串洩漏（L4）；ret2libc / ROP（L4–L5，見 [`ctf/pwn.md`](../../../ctf/pwn.md)；PR #6 的 `ctf/hardest/pwn.md` 有 ret2libc 本機重現）。
- **防禦對照**：`fgets(buf, sizeof buf, …)`；開 `-fstack-protector-strong`、`-D_FORTIFY_SOURCE=2`（本題編譯器已警告 `-Wstringop-overflow`，出題時刻意關掉）。
