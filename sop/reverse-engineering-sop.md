# 逆向工程 SOP / Reverse Engineering Workflow

拿到一個未知程式（binary / APK / .NET …）時的固定流程。工具見 [`../tools/reverse-engineering.md`](../tools/reverse-engineering.md)，CTF 版見 [`../ctf/reverse.md`](../ctf/reverse.md)。

> 分析可疑/惡意程式一律在**隔離 VM、斷網或 host-only** 環境（見 [`../tools/virtualization.md`](../tools/virtualization.md)），先拍快照。

## 1. 初步鑑別 / Triage

```bash
file sample            # 架構、類型、是否動態連結
strings -n 6 sample    # 撈可讀字串（URL、提示、flag 片段）
```

- 用 **Detect It Easy** 看是否加殼/編譯器；加殼（UPX）先 `upx -d`。
- 看檔案大小、匯入表（import）、是否有符號。

## 2. 靜態分析 / Static

- 丟 **Ghidra / IDA**，從 `main`（或進入點）開始讀。
- 找關鍵：**字串比較、判斷式、加解密、授權檢查**的位置。
- 重命名函式/變數，邊讀邊註解，畫出控制流程。
- 看匯入的 API（檔案/網路/加密）推測行為。

## 3. 動態分析 / Dynamic

- 靜態看不懂的點，下**斷點**動態觀察（gdb + pwndbg / x64dbg）。
- 看暫存器、堆疊、記憶體在關鍵點的值。
- 用 `ltrace`/`strace` 看呼叫的函式/系統呼叫；用 **frida** hook 函式看參數/回傳。

## 4. 重建邏輯 / Reconstruct

- 把看懂的演算法用 **Python 重寫**，驗證輸入輸出一致。
- 自製加密 → **逆算**；條件複雜 → 丟 **angr / z3** 自動求解。
- 反除錯（anti-debug）→ patch 掉檢查（改成 NOP / 跳轉），或動態繞過。

## 5. 產出 / Output

- CTF：算出正確輸入 / 還原 flag。
- 惡意分析：寫出行為摘要、IOC（網址、檔案雜湊、registry）、偵測規則（YARA）。

## 常見卡點 / Gotchas

- 看到一堆 `junk`：可能是混淆/花指令，找真正的分支。
- 找不到 `main`：靜態連結或自訂進入點，從 `entry` 追。
- 動態跑不起來：缺 libc / 參數 / 環境，用 `pwninit`、`patchelf`、提供輸入。

## 深入 / Go deeper

- [Nightmare 課程](https://guyinatuxedo.github.io/) · [crackmes.one](https://crackmes.one/) · [angr 範例](https://github.com/angr/angr-examples)
