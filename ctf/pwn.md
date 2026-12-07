# CTF — Pwn（二進位漏洞利用 / Binary Exploitation）

分析並利用程式記憶體漏洞，拿到 shell 或讀 flag。多為 Linux ELF，少數 Windows。

## 常見題型 / Common bugs

| 類別 | 說明 |
|---|---|
| **Stack Overflow** | 覆蓋返回位址，控制流程 |
| **ret2libc / ret2system** | 跳到 libc 的 `system("/bin/sh")` |
| **ROP** | 串接 gadget 繞過 NX（資料不可執行） |
| **Format String** | `printf(user_input)` 任意讀寫 |
| **Heap** | tcache / fastbin / unsorted bin 攻擊（use-after-free、double free） |
| **GOT / PLT 覆寫** | 改函式指標轉向 |
| **整數溢位 / off-by-one** | 邊界錯誤引發的記憶體破壞 |

## 保護機制 / Mitigations（先 `checksec`）

- **NX**：資料區不可執行 → 用 ROP / ret2libc
- **Canary**：堆疊金絲雀 → 需洩漏或繞過
- **PIE / ASLR**：位址隨機化 → 需 leak 位址
- **RELRO**：GOT 保護（Full RELRO 時 GOT 唯讀）

## 核心工具 / Tools

| 工具 | 用途 | 連結 |
|---|---|---|
| **pwntools** | Python 漏洞利用框架（必備） | [docs](https://docs.pwntools.com/) · [github](https://github.com/Gallopsled/pwntools) |
| **gdb + pwndbg / GEF** | 動態除錯 | [pwndbg](https://github.com/pwndbg/pwndbg) · [GEF](https://github.com/hugsy/gef) |
| **checksec** | 看保護機制（pwntools 內含） | — |
| **ROPgadget / ropper** | 找 ROP gadget | [ROPgadget](https://github.com/JonathanSalwan/ROPgadget) · [ropper](https://github.com/sashs/Ropper) |
| **one_gadget** | 找 libc 一發取 shell 的 gadget | [github](https://github.com/david942j/one_gadget) |
| **libc-database** | 由 leak 反查 libc 版本 | [github](https://github.com/niklasb/libc-database) |
| **patchelf / pwninit** | 換 libc / 準備環境 | [pwninit](https://github.com/io12/pwninit) |
| **Ghidra / IDA** | 反編譯看邏輯 | 見 [`reverse.md`](reverse.md) |

## 速查 / Quick approach

1. `file ./bin` + `checksec ./bin` → 看架構與保護。
2. 反編譯（Ghidra）找危險函式：`gets`、`read` 過長、`printf(user)`、`malloc/free`。
3. 本地 `gdb` 重現，算 offset（`cyclic`）。
4. 寫 pwntools 腳本：leak → 計算 → 打 payload → `p.interactive()`。
5. 本地通過後，改連遠端 `remote(host, port)` 拿 flag。

```python
from pwn import *
context.binary = e = ELF('./chall')
p = remote('host', 1337)        # 或 process('./chall') 本地
payload = b'A'*offset + p64(ret_target)
p.sendline(payload); p.interactive()
```

## 深入 / Go deeper

- [how2heap](https://github.com/shellphish/how2heap) — heap 利用技術全集
- [pwn.college](https://pwn.college/) — 系統化 pwn 教學
- [Nightmare](https://guyinatuxedo.github.io/) — pwn/逆向入門課程
- [ROP Emporium](https://ropemporium.com/) — 專練 ROP
