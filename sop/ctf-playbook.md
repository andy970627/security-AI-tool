# CTF 解題流程 / CTF Playbook

比賽當下的節奏，與賽後整理。題型工具見 [`../ctf/`](../ctf/)。完整作戰流程（賽前準備、分題、各類別打法、卡關停損、團隊分工、覆盤）見 [`competition-solving-sop.md`](competition-solving-sop.md)；各類別最難題手法與本機重現見 [`../ctf/hardest/`](../ctf/hardest/)。

## 賽前 / Before

- 環境就緒：Kali/Parrot VM、pwntools、Ghidra、Burp、Wireshark、CyberChef 開著。
- 手邊備好：[PayloadsAllTheThings](https://github.com/swisskyrepo/PayloadsAllTheThings)、[HackTricks](https://book.hacktricks.xyz/)、[GTFOBins](https://gtfobins.github.io/)、自己的 writeup 筆記。
- 看規則：flag 格式、計分（動態分數？）、提示扣分、是否允許自動化。

## 賽中 / During

1. **掃一遍所有題**，依分數/難度描述排序，先拿低分暖身題。
2. **一題一資料夾**：附件、筆記、嘗試紀錄各自分開。
3. **按題型進對應流程**：
   - Web → [`web-attack-sop.md`](web-attack-sop.md)
   - Reverse → [`reverse-engineering-sop.md`](reverse-engineering-sop.md)
   - Pwn / Crypto / Forensics / Misc → [`../ctf/`](../ctf/) 對應檔
4. **卡 20–30 分鐘就換題**，記下卡在哪，回頭再攻。
5. **自動化重複動作**（pwntools/script），人只做判斷。
6. 找到 flag **立刻交**，確認格式對。

## 解題心法 / Heuristics

- 題目**描述與檔名**常是提示。
- **先試最簡單的假設**（預設帳密、明顯字串、常見 payload）再往深走。
- 多人時**分工按題型**，開共用筆記同步進度。
- 真的沒頭緒：把輸入丟 CyberChef Magic、把 binary `strings` 一遍、把流量 Follow Stream。

## 賽後 / After（最重要的學習）

每題寫 **writeup**，這是進步最快的部分：

```markdown
## 題名（類別・分數）
- 考點：這題在考什麼技術
- 過程：怎麼發現、怎麼解（含關鍵指令/payload）
- 卡點：卡在哪、怎麼突破
- 學到：下次遇到類似題的招式
- flag：FLAG{...}
```

- 把新招式沉澱成自己的速查；對照別人的 writeup（[CTFtime](https://ctftime.org/) 有連結）補盲點。

## 深入 / Go deeper

- [CTF Field Guide](https://trailofbits.github.io/ctf/) · [CTFtime writeups](https://ctftime.org/writeups)
