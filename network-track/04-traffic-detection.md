# M4 · 流量分析與偵測 / Traffic Analysis & Detection（深度）

> 既有 [`../blue-team/threat-hunting.md`](../blue-team/threat-hunting.md)、[`../blue-team/soc-siem.md`](../blue-team/soc-siem.md) 偏主機/Sigma；本頁補**網路流量**的偵測深度：用 flow 與中繼資料（metadata）在**看不到 payload**（加密）時仍抓出惡意行為。偵測是 M1–M3 的另一面——拆得懂流量，才寫得出對的偵測。
>
> ⚠️ 本頁為防禦性內容；模擬攻擊流量只在自建實驗室產生。

## 0. 兩種視角：封包 vs 流 / Packets vs flows

- **封包級（Wireshark/Zeek）**：看得到每個欄位與 payload（未加密時）。精細但量大。
- **流級（NetFlow/IPFIX）**：只記每條連線的**摘要**——5-tuple（來源/目的 IP、埠、協定）＋起訖時間、封包數、位元組數、旗標。看不到內容，但量小、可長期保存，**加密也照記**。大規模偵測靠流。

## 1. NetFlow / IPFIX

一筆 flow record ≈「誰、在何時、對誰、用什麼協定、傳了多少」。IPFIX 是 NetFlow v9 的標準化後繼（可自訂欄位）。偵測能用的訊號：

- **連線關係**：誰對誰講話（建 baseline，抓新出現的異常對）。
- **量與比例**：上行/下行位元組比（資料外洩常是異常大的上行）。
- **時間型態**：連線間隔是否規律（beaconing，見 §3）。
- **sampling**：高速鏈路常抽樣（1/N），分析時要知道自己看的是抽樣後的量。

## 2. Zeek 與 Suricata / The two network sensors

| 工具 | 定位 | 產出 |
|---|---|---|
| **Zeek**（原 Bro） | 網路**分析/腳本**框架 | `conn.log`（每條連線）、`dns.log`、`http.log`、`ssl.log`、`x509.log`、`files.log`… 加上可寫腳本自訂偵測 |
| **Suricata** | **IDS/IPS**＋協定解析 | 比對規則告警、`eve.json`（flow/dns/tls/http 事件）、可做 IPS 阻斷 |

- **IDS vs IPS**：IDS（入侵偵測系統）只告警；IPS（入侵防禦系統）在線上可丟棄封包。IPS 要擺在流量路徑上。
- **規則**：Suricata 規則像 `alert tcp any any -> $HOME_NET 445 (msg:"..."; content:"|ff|SMB"; sid:...)`——比對協定、方向、內容特徵。公開規則集：ET Open。
- Zeek 的 `conn.log` 是做 flow 分析與 beaconing 偵測最常用的素材。

## 3. C2 beaconing 偵測 / Finding command-and-control

受控主機定期回連 C2（command-and-control，控制伺服器）領命令，留下的是**時間型態**而非內容特徵——所以加密也抓得到：

- **週期性（periodicity）**：連線間隔規律（例如每 60 秒 ±少量 jitter）。對同一對 (src,dst) 的連線時間取差分，**間隔的變異很小**＝可疑。
- **jitter/抖動**：好的 C2 會加隨機抖動掩飾，但仍比正常使用者規律。
- **小而規律的封包**：心跳通常短、大小相近。
- **上行/下行比**：領命令時下行小；回傳資料時上行變大。
- **長壽命連線**或**週期性新連線**到低信譽目的地（新網域、無人瀏覽卻固定連）。

做法：對 `conn.log`/flow 以 (src,dst) 分組，算連線時間的間隔序列，看**變異係數（stddev/mean）**是否接近 0。這正是練習 net8 要做的。

## 4. DNS 與加密流量的偵測 / DNS tunneling & encrypted

- **DNS 隧道/外洩**：把資料編碼進子網域查詢（`<base32-data>.evil.com`）。訊號：查詢名異常長、熵（entropy，隨機程度）高、單一網域查詢量暴增、大量 TXT/NULL 查詢。見 [`../tools/network-devices.md`](../tools/network-devices.md) 的 DNS 衛生。
- **加密流量**：看不到內容時改看**中繼資料**——
  - **JA3 / JA4**：把 TLS ClientHello 的欄位（版本、cipher suites、extensions…）雜湊成一個指紋，用來認出特定 client/惡意程式家族，不用解密（見 M6）。
  - **憑證/SNI**：ssl.log 的 server_name、憑證效期異常（自簽、剛簽發、效期極短）。
  - **時間與量**：beaconing（§3）在加密下照樣成立。

## 5. 偵測心法 / Principles

- **先 baseline 再抓異常**：沒有正常的樣子，就分不出異常。
- **組合訊號**：單一訊號誤報高；週期性＋低信譽目的地＋固定大小一起看才準。
- **base rate 謬誤**：再準的偵測，遇到巨量正常流量也會淹在誤報裡——要能排序與聚合。
- 把規則對到 ATT&CK（如 T1071 應用層協定、T1048 外洩），接 [`../blue-team/threat-hunting.md`](../blue-team/threat-hunting.md) 的偵測工程循環。

## 做中學 / Practice

→ [`labs/README.md`](labs/README.md) 的 **net8**（防禦向）：一個含大量雜訊連線的 pcap，其中一台主機以固定間隔對某目的地 beacon。用「對每個目的地算連線間隔的規律度」找出 C2，依時間重組它的 payload 取 flag。練的是**用時間型態而非內容抓 C2**。已驗證可解。

## 深入 / Go deeper

- [Zeek 文件](https://docs.zeek.org/)、[Suricata 文件](https://docs.suricata.io/)、[Emerging Threats 規則](https://rules.emergingthreats.net/)。
- [RITA（beaconing 分析開源工具）](https://github.com/activecm/rita)、[Malware-Traffic-Analysis.net](https://www.malware-traffic-analysis.net/)（真實 C2 流量）。
- JA3/JA4 見 [`06-encrypted-traffic.md`](06-encrypted-traffic.md)。
