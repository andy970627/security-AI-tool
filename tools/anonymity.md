# 隱藏 IP / 匿名 / Anonymity

在滲透測試中，常需要**隱藏來源 IP** 或**從指定出口連線**（繞過 IP 封鎖、模擬外部攻擊者、保護測試者身分）。

> ⚠️ **匿名不等於免責。** 匿名工具本身合法，但拿來做未授權入侵、攻擊、詐騙仍構成犯罪，而且實務上也常被追查到。只在 **CTF、研究、已授權測試** 用。見 [`../DISCLAIMER.md`](../DISCLAIMER.md)。

## 工具 / Tools

| 工具 | 用途 | 連結 |
|---|---|---|
| **Tor** | 洋蔥路由匿名網路 | [torproject.org](https://www.torproject.org/) |
| **proxychains-ng** | 強制任何程式走 proxy/Tor | [github](https://github.com/rofl0r/proxychains-ng) |
| **WireGuard** | 現代輕量 VPN（可自架） | [wireguard.com](https://www.wireguard.com/) |
| **OpenVPN** | 老牌 VPN | [openvpn.net](https://openvpn.net/) |
| **VPS / 跳板** | 用雲端主機當出口 IP | 各雲端商 |

## 常見用法 / Usage

```bash
# 讓工具走 Tor（先 sudo systemctl start tor）
proxychains4 curl https://example.com        # 授權目標
proxychains4 nmap -sT -Pn <授權目標>

# proxychains 設定：/etc/proxychains4.conf
# 末行加： socks5 127.0.0.1 9050   （Tor 預設埠）
```

## 觀念 / Notes

- **nmap 透過 proxychains**：只能用 TCP connect 掃描（`-sT`），SYN 掃描不會走 proxy。
- **DNS 洩漏**：確認 DNS 也走 proxy（proxychains 的 `proxy_dns`），否則來源仍可能曝光。
- **VPN vs Tor**：VPN 信任供應商、速度快；Tor 匿名性高、慢。測試常用**自架 VPS/VPN**做可控出口。
- **紀錄**：授權測試要保留自己的來源 IP/時間紀錄，方便對方對帳，別真的「完全隱形」。

## 深入 / Go deeper

- [Tor Project 文件](https://support.torproject.org/)
- [awesome-pentest — Anonymity 區段](https://github.com/enaqx/awesome-pentest)
