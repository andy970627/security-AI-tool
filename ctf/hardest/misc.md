# Misc — 最難題重解

> Misc 什麼都考，但高難度最常見的是 **pyjail（Python 沙箱逃逸）**、受限 shell 逃逸、esoteric/自訂機器，以及把多種小技巧串起來。pyjail 幾乎是每場賽的招牌硬題。

## 代表最難題 / Landmark problems

### pyjail 沙箱逃逸（⚪ 僅 writeup 脈絡）
- **來源**：[TSJ CTF 2022 "Just a pyjail"（maple3142）](https://github.com/maple3142/My-CTF-Challenges/blob/master/TSJ%20CTF%202022/Just%20a%20pyjail/README.md)、[RobinJadoul pyjail 技法](https://gist.github.com/RobinJadoul/90e4d3fb65b29db1b6f8eaee26b89983)、[Gynvael：Python sandbox escape 整理](https://gynvael.coldwind.pl/n/python_sandbox_escape)、[ctftime pyjail writeups #34550](https://ctftime.org/writeup/34550)。
- **考點**：出題者層層封堵——清空 `__builtins__`、黑名單關鍵字、AST 審查、限制可用字元（no underscore / no quotes / 字元數上限）、audit hook。選手要從殘留的物件圖找回能力。
- **打法脈絡**：① 盤點被禁了什麼（名稱/字元/AST/builtins）；② 從 `().__class__.__bases__[0].__subclasses__()` 或 `type.__subclasses__` 走物件圖，找回帶真實 `__builtins__` 的 class；③ 以字串切接/編碼/`getattr` 繞字面過濾；④ 取回 `open/system/exec` 讀 flag。進階題還要繞 `audit`（`sys.addaudithook`）與字元限制。

## 🟢 本機重現 — pyjail 物件圖逃逸 — [`repro/misc/`](repro/misc/)
- **靶**（[`jail.py`](repro/misc/jail.py)）：`eval(code, {"__builtins__":{}}, {})`，並黑名單 `import/eval/exec/os/system/subprocess/open/popen/compile` 等。直打 `open('flag.txt').read()` 會被擋。
- **逃逸**（[`solve_misc.py`](repro/misc/solve_misc.py)）：
  - 逆向者先**離線枚舉** `().__class__.__bases__[0].__subclasses__()`，找出 `__init__.__globals__` 仍帶真實 `__builtins__` 的 class 索引（本機為 `_WeakValueDictionary`，索引 121）；
  - payload 用字串切接 `'op'+'en'` 繞過 `open` 字面過濾，經該 class 的 globals 取回真實 `open` 讀檔；
  - payload 自檢不含任何黑名單連續子字串才送入。
- **驗證輸出**：
  ```
  [*] gadget 子類別索引 = 121 → _WeakValueDictionary
  [*] jail 回傳 = 'FLAG{pyj4il_bases_mro_br34k0ut_no_imp0rt}\n'
  ```
- **可遷移點**：pyjail 的通解是「封得了名稱，封不了物件圖」；只要能跑運算式、物件圖沒被斬斷，幾乎都能繞回 builtins。字面過濾用切接/`chr`/`getattr` 破；真正難的是字元白名單與 audit hook。

## 高難度 Misc 判題法
| 看到 | 多半是 | 先試 |
|---|---|---|
| 受限 `eval`/`exec` | pyjail | 物件圖找回 builtins、繞字面 |
| 禁底線/引號/限字元 | 字元受限 jail | `[]`/運算子/f-string 技巧、位元組構造 |
| 自訂 bytecode/機器 | esoteric VM | 寫解譯器或 SMT |
| 一串編碼/壓縮層 | 編碼套娃 | CyberChef Magic 逐層剝 |
| QR/音訊/圖像隱藏 | 多模態 | 對應工具（zbar/頻譜/stego） |

Misc 題型清單見 [`../misc.md`](../misc.md)。
