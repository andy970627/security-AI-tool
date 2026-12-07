# 封包 / 網路工具 / Packet & Network Tools

抓取與分析網路流量。**只在你自己的網路、CTF 環境或授權範圍內抓包**；在他人網路竊聽/中間人可能觸法（見 [`../DISCLAIMER.md`](../DISCLAIMER.md)）。攔封包流程見 [`../sop/packet-capture-sop.md`](../sop/packet-capture-sop.md)。

## 抓包 / 分析 Capture & Analyze

| 工具 | 用途 | 連結 |
|---|---|---|
| **Wireshark / tshark** | 圖形/CLI 封包分析（必備） | [wireshark.org](https://www.wireshark.org/) |
| **tcpdump** | 輕量 CLI 抓包 | [tcpdump.org](https://www.tcpdump.org/) |
| **ngrep** | 以字串過濾封包 | 內建於多數發行版 |
| **netsniff-ng** | 高效能抓包工具組 | [netsniff-ng.org](http://netsniff-ng.org/) |

## HTTPS / 應用層代理 App-layer proxy

| 工具 | 用途 | 連結 |
|---|---|---|
| **mitmproxy** | 攔截/改 HTTP(S)、可腳本化 | [mitmproxy.org](https://mitmproxy.org/) |
| **Burp Suite** | Web 攔截（裝 CA 看 HTTPS） | [portswigger](https://portswigger.net/burp) |

## 封包構造 / 中間人 Crafting & MITM（限授權/自有網路）

| 工具 | 用途 | 連結 |
|---|---|---|
| **Scapy** | Python 構造/解析封包 | [scapy.net](https://scapy.net/) |
| **bettercap** | 網路攻擊框架（MITM、嗅探） | [bettercap.org](https://www.bettercap.org/) |
| **Ettercap** | ARP 欺騙 / MITM | [ettercap-project.org](https://www.ettercap-project.org/) |

## 速查 / Quick tips

- 看 HTTPS 內容要在**端點裝自己的 CA**（mitmproxy/Burp），不是「破解」TLS。
- Wireshark 常用：`http`、`tcp.port==80`、`ip.addr==x.x.x.x`、Follow Stream、Export Objects。
- 抓包要指定介面：`sudo tcpdump -i eth0 -w out.pcap`。

## 深入 / Go deeper

- [Wireshark 官方教學](https://www.wireshark.org/docs/)
- [封包分析（Forensics 角度）](../ctf/forensics.md)
