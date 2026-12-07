# CTF — Crypto（密碼學 / Cryptography）

利用密碼學的**實作或參數弱點**還原明文或金鑰。重點是數學與找已知攻擊，不是暴力破密。

## 常見題型 / Common attacks

| 類別 | 攻擊點 |
|---|---|
| **古典密碼** | Caesar、Vigenère、substitution、XOR（頻率分析） |
| **RSA** | 小 e、低私鑰（Wiener）、共模、相近質數（Fermat）、已知明文、factordb 查得到 n |
| **AES / 區塊** | ECB 可偵測/切換、CBC padding oracle、CTR nonce 重用 |
| **Hash** | length extension attack、碰撞、彩虹表 |
| **PRNG** | 可預測亂數、種子已知（Mersenne Twister 還原） |
| **ECC / DLP** | 弱曲線、小子群 |
| **格 / Lattice** | LLL 解背包、coppersmith |

## 核心工具 / Tools

| 工具 | 用途 | 連結 |
|---|---|---|
| **CyberChef** | 編碼/古典密碼/雜湊瑞士刀 | [gchq.github.io](https://gchq.github.io/CyberChef/) |
| **SageMath** | 數論/代數/格運算（crypto 主力） | [sagemath.org](https://www.sagemath.org/) |
| **pycryptodome** | Python 密碼學函式庫 | [github](https://github.com/Legrandin/pycryptodome) |
| **RsaCtfTool** | 自動化 RSA 攻擊 | [github](https://github.com/RsaCtfTool/RsaCtfTool) |
| **factordb** | 查已知質因數分解 | [factordb.com](http://factordb.com/) |
| **z3 / sympy** | 約束求解 / 符號數學 | [z3](https://github.com/Z3Prover/z3) |
| **hashcat / john** | 雜湊/密碼破解 | [hashcat](https://hashcat.net/hashcat/) · [john](https://www.openwall.com/john/) |

## 速查 / Quick approach

1. **辨識**：看格式（Base64？hex？PEM 公鑰？）、給了什麼參數（n, e, c？）。
2. **RSA**：先 factordb 查 n；小 e 試開根號；n 相近試 Fermat；多組同 n 試共模。
3. **古典/XOR**：丟 CyberChef「Magic」或頻率分析。
4. **區塊密碼**：看 mode——ECB 可做切塊、CBC 試 padding oracle。
5. **寫腳本**：用 pycryptodome / SageMath 把攻擊實作出來。

```python
# RSA 小範例：已知 p,q,e,c
from Crypto.Util.number import inverse, long_to_bytes
n=p*q; phi=(p-1)*(q-1); d=inverse(e,phi)
print(long_to_bytes(pow(c,d,n)))
```

## 深入 / Go deeper

- [CryptoHack](https://cryptohack.org/) — 互動式密碼學練習（強烈推薦）
- [A Graduate Course in Applied Cryptography](https://toc.cryptobook.us/) — 理論
- [RSA 攻擊整理](https://github.com/RsaCtfTool/RsaCtfTool) — 看它支援哪些攻擊就知道有哪些
