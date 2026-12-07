# 攔封包 SOP / Packet Capture Workflow

抓取與分析網路流量的固定流程。工具見 [`../tools/network-packet.md`](../tools/network-packet.md)，鑑識角度見 [`../ctf/forensics.md`](../ctf/forensics.md)。

> ⚠️ **只在自有網路、CTF 環境或書面授權範圍內抓包。** 竊聽他人通訊可能違反《刑法》妨害電腦使用罪與《通訊保障及監察法》。

## 1. 規劃 / Plan

- 目的是什麼：抓某服務流量？找異常？還原檔案？CTF 分析既有 pcap？
- 抓**哪段**：本機？區網？特定主機/埠？避免抓無關的大量流量。
- 確認授權與範圍。

## 2. 選介面與位置 / Interface & placement

```bash
ip a                      # 看網卡名（eth0 / wlan0 …）
# 區網監聽需能看到目標流量：SPAN/mirror port、hub、或（授權下）ARP 技術
```

- 無線需 monitor mode；交換式網路預設只看得到自己的流量。

## 3. 抓取 / Capture

```bash
sudo tcpdump -i eth0 -w capture.pcap           # 存檔，之後慢慢分析
sudo tcpdump -i eth0 'tcp port 80' -w web.pcap # 先過濾，檔案才不會爆
```

- 大流量先用 capture filter（BPF）縮小；要看 HTTPS 內容見第 5 點。

## 4. 分析 / Analyze（Wireshark）

- display filter 常用：`http`、`dns`、`tcp.port==443`、`ip.addr==x.x.x.x`、`http.request`。
- **Follow Stream**：還原整段 TCP/HTTP 對話。
- **Statistics → Conversations / Protocol Hierarchy**：看誰在跟誰講、用什麼協定。
- **File → Export Objects → HTTP**：把傳輸的檔案抽出來。

## 5. 看加密流量 / TLS

- 不是「破解」TLS。做法：在端點用 **mitmproxy / Burp** 當代理並**安裝自己的 CA**；或用 `SSLKEYLOGFILE` 環境變數讓瀏覽器匯出金鑰給 Wireshark 解。
- 只對你能控制的端點做。

## 6. 產出 / Output

- 摘要發現（可疑連線、明文憑證、外洩資料、IOC）。
- 需要時附過濾後的 pcap 片段與時間戳。

## 深入 / Go deeper

- [Wireshark 文件與範例 pcap](https://wiki.wireshark.org/SampleCaptures) · [Malware-Traffic-Analysis.net](https://www.malware-traffic-analysis.net/)
