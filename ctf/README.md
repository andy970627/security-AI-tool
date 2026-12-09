# CTF 作戰區 / CTF Playbook

這是本庫**主力**。CTF（Capture The Flag）是資安競賽，目標是找出藏在題目裡的 `flag`（通常長得像 `FLAG{...}` 或 `picoCTF{...}`）。

## 兩種賽制 / Formats

- **Jeopardy（解題式）**：按題型分類（Web/Pwn/Reverse/Crypto/Forensics/Misc），各題獨立給分。AIS3 pre-exam、My First CTF、金盾獎初賽多為此類。
- **Attack-Defense（攻防式）**：每隊有一組服務，要**防守自己**（修補）同時**攻擊別人**（打漏洞拿 flag）。金盾獎／神盾盃決賽常走這類擬真攻防。

## 六大題型 / Categories

| 題型 | 一句話 | 檔案 |
|---|---|---|
| **Web** | 打網站漏洞（SQLi、XSS、SSRF…） | [`web.md`](web.md) |
| **Pwn** | 二進位漏洞利用（溢位、ROP、heap） | [`pwn.md`](pwn.md) |
| **Reverse** | 逆向分析程式找出邏輯 | [`reverse.md`](reverse.md) |
| **Crypto** | 破解密碼學弱點（RSA、AES…） | [`crypto.md`](crypto.md) |
| **Forensics** | 鑑識：封包、記憶體、隱寫 | [`forensics.md`](forensics.md) |
| **Misc** | 雜項：OSINT、腳本、跳脫沙箱 | [`misc.md`](misc.md) |

> 完整解題流程見 [`../sop/ctf-playbook.md`](../sop/ctf-playbook.md)；從報名到覆盤的完整作戰流程見 [`../sop/competition-solving-sop.md`](../sop/competition-solving-sop.md)。

## 歷屆最難題重解 / Hardest problems

各類別**公認最難題**的手法拆解、官方來源、難度依據，以及可直接改用的**本機重現解題骨架**（6 類 8 題全驗證），見 [`hardest/`](hardest/)。

## 環境建置 / Setup

```bash
# 基底：Kali 或 Parrot（跑在虛擬機裡，見 ../tools/virtualization.md）
# Python 工具鏈
python3 -m pip install pwntools requests pycryptodome
# 逆向：Ghidra（免費）、radare2/rizin
# 常備：gdb + pwndbg、Burp Suite、Wireshark、CyberChef（線上）
```

建議把常用工具與 payload 清單放手邊：[PayloadsAllTheThings](https://github.com/swisskyrepo/PayloadsAllTheThings)、[HackTricks](https://book.hacktricks.xyz/)、[GTFOBins](https://gtfobins.github.io/)。

## 比賽心法 / Mindset

1. **先看全部題目**，挑分數低、描述簡單的先拿（暖身 + 累積信心）。
2. **讀題目描述與附件名稱**，常有暗示（檔名、hint、分類）。
3. **卡住就換題**，別在一題耗死；記下你試過什麼。
4. **自動化重複動作**（用 pwntools / script），手動只做判斷。
5. **存 writeup**：賽後整理，每一題學到的招式都寫下來（見 [`../sop/ctf-playbook.md`](../sop/ctf-playbook.md)）。

## 練習平台 / Practice

| 平台 | 取向 |
|---|---|
| [picoCTF](https://picoctf.org/) | 新手最佳起點 |
| [OverTheWire](https://overthewire.org/wargames/) | Linux / 基礎 wargame |
| [pwnable.tw](https://pwnable.tw/) · [pwnable.kr](http://pwnable.kr/) | Pwn 專練 |
| [HackTheBox](https://www.hackthebox.com/) · [TryHackMe](https://tryhackme.com/) | 滲透 / 機器 |
| [CTFtime](https://ctftime.org/) | 全球賽程表 + 歷屆 writeup |
| [crackmes.one](https://crackmes.one/) | 逆向專練 |

## 深入 / Go deeper

- [apsdehal / awesome-ctf](https://github.com/apsdehal/awesome-ctf)
- [CTF Field Guide](https://trailofbits.github.io/ctf/)
