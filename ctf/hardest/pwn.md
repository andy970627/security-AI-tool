# Pwn — 最難題重解

> 二進位利用的高難度集中在**堆（heap）利用**與**現代緩解繞過**（ASLR/NX/PIE/CET/seccomp）。頂級賽的 pwn 常要串多個原語：leak → 任意寫 → 控流 → ROP/one-gadget。

## 代表最難題 / Landmark problems

### DEF CON Quals 堆題 & how2heap 技法庫（⚪ 僅 writeup 脈絡）
- **來源**：主辦題庫 [Nautilus-Institute/quals-2022](https://github.com/Nautilus-Institute/quals-2022)、[oooverflow.io](https://oooverflow.io/)；技法百科 [shellphish/how2heap](https://www.mintlify.com/shellphish/how2heap/resources/ctf-challenges)；可開靶的 [pwn.college CTF archive](https://pwn.college/ctf-archive/)。
- **難度依據**：DEF CON Quals 是世界賽門票，pwn 壓軸常數隊解出；題目綁特定 glibc 版本、開滿緩解。
- **典型考點**：tcache poisoning、fastbin dup、House of (Spirit/Orange/Force/Einherjar…)、off-by-one/null、UAF、`__free_hook`/`__malloc_hook`/IO_FILE 劫持（新 glibc 改打 `_IO_2_1_stdout_` 與 FSOP）。
- **打法脈絡**：① 認 glibc 版本與緩解（`checksec`、`ldd`）；② 找漏洞原語（溢位/UAF/double free）；③ 洩漏 libc 與 heap base；④ 把原語升級成任意位址寫；⑤ 劫持控制資料（hook/FSOP/GOT）→ `system("/bin/sh")` 或 ORW 繞 seccomp 讀 flag。
- **未在本機重現**：原題需對應 glibc 與遠端服務；此處以可自建、同骨架的 leak→ret2libc 驗證核心流程。

## 🟢 本機重現 — leak libc → ret2libc ROP — [`repro/pwn/`](repro/pwn/)
- **靶**（[`vuln.c`](repro/pwn/vuln.c)）：`read()` 棧溢位；NX 開、PIE 關、無 canary，附一枚 `pop rdi;ret` gadget（模擬真實目標常有的充足 gadget）。
- **利用**（[`solve_pwn.py`](repro/pwn/solve_pwn.py)，pwntools）：
  - **階段 1**：ROP 呼叫 `puts(puts@got)` 洩漏 libc 真實位址，回到 `main` 做二次溢位；由 `leak − libc.sym['puts']` 算出 libc base。
  - **階段 2**：ROP `system("/bin/sh")`（補一枚 `ret` 處理 movaps 16-byte 對齊）。
- **驗證輸出**：取得 shell 後 `id;cat flag` →
  ```
  uid=0(root) ...
  flag{pwn_ret2libc_leak_then_system_shell}
  ```
- **可遷移點**：leak 是現代 pwn 的命脈（無 leak 難繞 ASLR）；對齊、回 main 二打、以 pwntools `ELF/ROP` 自動找 gadget，都是通用骨架。真實堆題把「階段 2 的控流」換成 hook/FSOP 劫持即可。

## 高難度 Pwn 判題法
| 看到 | 多半是 | 先做 |
|---|---|---|
| malloc/free 可控大小與次數 | 堆題 | 認 glibc 版本→選 House of 技法 |
| free 後指標還能用 | UAF | 佔位改寫、tcache poison |
| 溢位一個 byte/null | off-by-one | chunk size 竄改、overlap |
| 有 `printf(user)` | 格式字串 | 任意讀寫、改 GOT/返回位址 |
| 開 seccomp 禁 execve | 沙箱 | ORW（open-read-write）讀 flag |
| 全緩解滿、無 leak 點 | 要先造 leak | 部分覆寫、brute 低位元、side channel |

記憶體利用細節見 [`../pwn.md`](../pwn.md)、進階（kernel/瀏覽器）見 [`../../red-team/advanced-exploitation.md`](../../red-team/advanced-exploitation.md)。
