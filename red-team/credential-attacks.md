# 密碼與憑證攻擊 / Password & Credential Attacks

> **只破解你自己擷取或靶場提供的 hash；線上噴灑屬侵入行為，需授權並注意鎖定政策。** 見 [`../DISCLAIMER.md`](../DISCLAIMER.md)。

破解與噴灑把「列舉」接到「存取」。hashcat/john 的熟練度在 CTF crypto 旁支與每一場 AD 攻防都會被考。

## 工具 / Tools

| 工具 | 用途 | 連結 |
|---|---|---|
| **hashcat** | GPU 離線破解，模式最全 | [site](https://hashcat.net/hashcat/) |
| **John the Ripper (jumbo)** | CPU 破解、格式廣、`*2john` 轉檔工具多 | [github](https://github.com/openwall/john) |
| **hydra** | 線上服務爆破（SSH/FTP/HTTP…） | [github](https://github.com/vanhauser-thc/thc-hydra) |
| **medusa** | 另一款平行線上爆破 | [github](https://github.com/jmk-foofus/medusa) |
| **NetExec** | 密碼噴灑（lockout-aware） | [github](https://github.com/Pennyw0rth/NetExec) |
| **Responder** | LLMNR/NBT-NS 毒化擷取 NetNTLM | [github](https://github.com/lgandx/Responder) |
| **Mimikatz** | 從記憶體取憑證/票據（Windows） | [github](https://github.com/gentilkiwi/mimikatz) |
| **secretsdump.py** | 遠端/離線匯出 hash（含 DCSync） | [github](https://github.com/fortra/impacket) |
| **SecLists** | 字典與常見密碼清單 | [github](https://github.com/danielmiessler/SecLists) |

## SOP

```
1. 辨識 hash 類型（hashid / hashcat --identify / 樣本比對）
2. 選 hashcat mode（-m）：
   - 1000 NTLM、1800 sha512crypt、13100 Kerberoast(RC4)、18200 AS-REP、22000 WPA
3. 策略：先 rockyou + best64 規則 → 再大字典 → 再遮罩/組合
4. 線上噴灑：一個常見密碼對多帳號，控速、先確認鎖定政策（避免鎖死帳號）
5. 內網未加密協定：Responder 毒化擷取 NetNTLMv2 → 離線破解或 relay
```

範例：

```bash
hashcat --identify hash.txt
hashcat -m 1000 ntlm.txt rockyou.txt -r rules/best64.rule
# 密碼噴灑（注意：先查鎖定閾值，控制嘗試次數）
nxc smb <range> -u users.txt -p 'Winter2026!' --continue-on-success
```

## 字典與規則心法

- rockyou 打底，`best64`/`OneRuleToRuleThemAll` 規則擴充；企業情境加「公司名＋年份＋符號」客製字典（cewl 爬網站產字）。
- 破不出來多半是「字典不對」而非算力不足；先想目標的命名習慣。

## 實驗室走查 / Lab walkthrough

- CrackMe 類題、HTB「Crypto/Password Attacks」module；自建 AD 靶域（見 [`active-directory.md`](active-directory.md) 的 GOAD）練 Kerberoast → hashcat 全流程。
- 練法：對自建 Windows VM 用 Responder 擷取自己的 NetNTLMv2，再離線破，體會「未加密協定＝憑證外洩」。

## 偵測 / 防禦對應

| 攻擊 | 偵測 | 強化 |
|---|---|---|
| 密碼噴灑 | 多帳號 4625（同來源、同密碼模式） | MFA、鎖定政策、禁用常見密碼 |
| LLMNR/NBT-NS 毒化 | 內網出現未預期的名稱解析回應 | 關閉 LLMNR/NBT-NS、SMB signing |
| 記憶體取憑證 | LSASS 存取、Mimikatz 特徵 | Credential Guard、LSA Protection |

## 深入 / Go deeper

- [hashcat example hashes（mode 對照）](https://hashcat.net/wiki/doku.php?id=example_hashes)
- [HackTricks — Brute Force / Credentials](https://book.hacktricks.xyz/)
