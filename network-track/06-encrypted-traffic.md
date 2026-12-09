# M6 · 加密流量 / Encrypted Traffic（深度）

> 抓包看 TLS 的入門見 [`../sop/packet-capture-sop.md` §5](../sop/packet-capture-sop.md)、密碼學誤用見 [`../appsec/crypto-weaknesses.md`](../appsec/crypto-weaknesses.md)。本頁補**深度**：TLS 握手逐欄位怎麼讀、加密下**看得到什麼、看不到什麼**、授權環境怎麼合法解密、以及不解密也能用的**指紋化**。
>
> ⚠️ **只對你擁有或獲授權的端點做解密/MITM。** 攔截他人加密通訊可能違反《刑法》與《通訊保障及監察法》。本頁的 MITM 只談**在自有端點上**的合法做法。

## 0. 加密不是黑盒：握手是明文的

TLS 連線一開始的**握手（handshake）在加密生效前是明文**——所以就算你解不開應用資料，仍能從 ClientHello/ServerHello、憑證（TLS 1.2）、SNI 等中繼資料得到大量情報。拆得懂握手，是加密流量分析的核心。

## 1. TLS record layer（最外層框架）

TLS 把資料切成 record，每個 record 前有 5 bytes 標頭：

| offset | 長度 | 欄位 |
|---|---|---|
| 0 | 1 | Content Type：22=Handshake、23=Application Data、20=ChangeCipherSpec、21=Alert |
| 1 | 2 | Version（legacy，大端，如 0x0303=TLS1.2） |
| 3 | 2 | Length（此 record 後續長度，大端） |

握手訊息疊在 Content Type 22 的 record 裡。

## 2. ClientHello 逐欄位 / Dissecting ClientHello

Handshake record 內（Handshake type 1 = ClientHello）：

```
Handshake Type (1)  = 0x01
Length (3)
client_version (2)              # legacy，TLS1.3 仍填 0x0303
random (32)                     # 含時間戳/亂數
session_id         : len(1) + bytes
cipher_suites      : len(2) + 每個 2 bytes 的套件代碼   ← 指紋重點
compression_methods: len(1) + bytes
extensions         : len(2) + 一連串 TLV(type u16, len u16, data)
```

重要 extension（都是 TLV，練 M1 的 parser 就會拆）：

- **server_name（0x0000，SNI）**：要連的主機名，**明文**（除非用 ECH）。加密流量裡最有用的情報之一。
- **ALPN（0x0010）**：協商 h2/http1.1 等。
- **supported_groups（0x000a）/ key_share / signature_algorithms**：密碼學偏好，連同 cipher_suites 構成 client 指紋。

> 練習 net10 就是手拆這整串，抽出 SNI 與 cipher suites，並從一個廠商 extension 取 flag。

## 3. TLS 1.2 vs 1.3：看得到什麼變少了

| 項目 | TLS 1.2 | TLS 1.3 |
|---|---|---|
| 憑證（server cert） | **明文**可見 | **加密**（握手後段加密），看不到 |
| SNI | 明文 | 明文（除非 **ECH**，Encrypted Client Hello，把 SNI 也加密） |
| ClientHello | 明文 | 明文（指紋仍可做） |
| 握手往返 | 2-RTT | 1-RTT（0-RTT 可選） |

重點：TLS 1.3 讓「靠憑證辨識」變難，分析更仰賴 **ClientHello 指紋**與**流量型態**（M4）。ECH 普及後連 SNI 都看不到，偵測會更依賴 metadata。

## 4. 授權環境的合法「解密」 / Authorized visibility

不是「破解」TLS，而是**在你能控制的端點**取得金鑰：

- **SSLKEYLOGFILE**：讓你自己的瀏覽器/程式把工作階段金鑰寫檔，餵給 Wireshark 解自己的流量（除錯/分析自有流量）。
- **企業 TLS 檢查代理**：在**自有受管端點**安裝企業 CA，代理對外重新建立 TLS、檢查內容。**前提是端點與 CA 都是你的**；對使用者隱匿地做、或對非受管裝置做，涉隱私與法律。
- **憑證釘選（pinning）**會讓上述失敗——這是 app 刻意防 MITM，逆向 app 時要處理（見 [`../sop/android-re-sop.md`](../sop/android-re-sop.md)、[`../sop/ios-re-sop.md`](../sop/ios-re-sop.md)）。

## 5. 指紋化：不解密也能辨識 / Fingerprinting

把握手欄位雜湊成一個穩定指紋，用來認出特定 client/工具/惡意程式家族——**不需要解密**：

- **JA3**：對 ClientHello 取「version,ciphers,extensions,supported_groups,ec_point_formats」串成字串再 MD5。同一支程式/函式庫的 JA3 穩定。
- **JA4（JA4+）**：JA3 的後繼，更細、更抗規避（分段、含 ALPN/數量等），是目前較推薦的做法。
- **JA3S / JA4S**：對 ServerHello 做，辨伺服器端。
- **HASSH**：對 SSH 握手做同樣的事。

用途：在加密流量裡標記已知惡意工具的指紋、建立 client 基線抓異常（呼應 M4 的加密流量偵測）。

## 6. 偵測對應 / Detection map

| 想抓什麼 | 不解密能用的訊號 |
|---|---|
| 特定惡意 client/C2 框架 | JA3/JA4 指紋比對 |
| 可疑伺服器 | 自簽/剛簽發/效期極短憑證（TLS1.2）、JA3S |
| 連去哪 | SNI（未用 ECH 時）、DNS（M4） |
| 隱蔽通道 | beaconing 時間型態（M4），加密下照樣成立 |

## 做中學 / Practice

→ [`labs/README.md`](labs/README.md) 的 **net10**（防禦向）：從 pcap 手拆一個 TLS ClientHello——走 record layer → handshake → 逐欄位 → extensions（TLV），抽出 SNI 與 cipher suites，並從一個廠商 extension 取出 flag。練的是「加密連線的握手仍可逐欄位剖析、取得情報」。已驗證可解。

## 深入 / Go deeper

- RFC 5246（TLS 1.2）、RFC 8446（TLS 1.3）、RFC 9001（QUIC 的 TLS）。
- [JA4+ 指紋（FoxIO）](https://github.com/FoxIO-LLC/ja4)、[Wireshark TLS 解密（SSLKEYLOGFILE）教學](https://wiki.wireshark.org/TLS)。
- ECH 說明（Cloudflare/IETF）：SNI 加密對偵測的影響。
