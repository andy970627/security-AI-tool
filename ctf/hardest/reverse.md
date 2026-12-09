# Reverse — 最難題重解

> 逆向的天花板幾乎都在 **Flare-On**（Mandiant／Google FLARE 團隊年度賽，六週、十題左右，壓軸常是自製虛擬機或重度混淆）。核心能力：讀懂 dispatcher、把 VM 語意抽成方程式、再用 SMT 反解。

## 代表最難題 / Landmark problems

### Flare-On 歷屆壓軸（⚪ 僅 writeup 脈絡）
- **來源**：[flare-on.com](https://flare-on.com/)；官方解答每年發布，如 [Flare-On 9 官方解](https://cloud.google.com/blog/topics/threat-intelligence/flareon10-challenge-solutions/)、[Flare-On 9 "wizardcult" 題說明 PDF](https://services.google.com/fh/files/misc/challenge-10-wizardcult-en.pdf)、第三方 [Elastic Flare-On 9 全解](https://www.elastic.co/security-labs/flare-on-9-solutions-burning-down-the-house)、[flareon9 writeups](https://github.com/m4drat/flareon9-writeups)。
- **難度依據**：Flare-On 每年完成全部題目者常僅數百人（跨全球），壓軸題個位數%完賽；被業界視為最硬的持續性 RE 賽。
- **典型考點**：自製位元組碼 VM（要先逆出整台解譯器）、.NET／原生混淆、反調試、自改碼、把關卡包成 D&D 規則書(第 9 屆 wizardcult)。
- **打法脈絡**：① triage（檔案型別、殼、語言）；② 找 main dispatcher 與 opcode 表；③ 把每個 opcode 的語意寫成模擬器或直接抽成約束；④ 用 z3 反解輸入 → 得 key/flag；⑤ 對照官方解補盲點。

## 🟢 本機重現 — 自製 VM 位元組碼 crackme — [`repro/reverse/`](repro/reverse/)
把 Flare-On 式「VM 逆向」濃縮成可完整跑的小題：

1. **出題者側**（[`vmcrackme.c`](repro/reverse/vmcrackme.c)）：一台 4 暫存器 stack VM，位元組碼對 32-byte 輸入做 `XOR→加常數→ROL→跨位元組進位` 的混合後比對內嵌 target。位元組碼與 target 以 8-byte magic 置於 `.rodata`。
2. **解題側**（[`solve_vm.py`](repro/reverse/solve_vm.py)）——**完全從編譯後的 binary 逆**，不看原始碼：
   - `objdump -s -j .rodata` 碾出位元組碼與 target（`objdump -t` 定位 `TARGET_DATA` 符號位址）；
   - 把 VM 語意在 **z3** 裡符號化模擬（含跨位元組狀態 reg1），加可列印約束；
   - 解出 32-byte 輸入，**回灌編譯好的 binary** 確認印出 `Correct!`。
- **驗證輸出**：
  ```
  [*] z3 反解輸入 = vm_r3v3rs1ng_1s_just_emul4t10n!!
  [*] 回灌 binary 驗證 => Correct! flag=FLAG{vm_r3v3rs1ng_1s_just_emul4t10n!!}
  ```
- **學到的可遷移點**：面對 VM 題不要逐指令手追，先抽 opcode 表→模擬器→SMT；跨位元組的狀態耦合交給 solver，不要手算。

## 高難度 Reverse 判題法
| 看到 | 多半是 | 先做 |
|---|---|---|
| 大 switch/跳表、自訂 opcode | VM 解譯器 | 抽 opcode 表→模擬器/SMT |
| 一堆 xor/算術後比對固定陣列 | 可逆變換 or 約束 | z3 反解 |
| .NET、被 ConfuserEx | 混淆 | de4dot/dnSpy、去混淆後再讀 |
| 反調試、自改碼 | packer/anti-RE | 動態 dump、硬體斷點 |
| 時間/硬體相關檢查 | 環境指紋 | patch 跳過、模擬器補值 |

外部練習階梯（Flare-On→pwn.college→crackmes）見 [`../../labs/re/ladder.md`](../../labs/re/ladder.md)；逆向總流程 [`../../sop/reverse-engineering-sop.md`](../../sop/reverse-engineering-sop.md)。
