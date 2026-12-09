# M3 · 內網橫移內部機制 / Lateral Movement Internals（深度）

> 廣度做法見 [`../red-team/lateral-movement.md`](../red-team/lateral-movement.md)（pivoting/tunneling）、[`../red-team/active-directory.md`](../red-team/active-directory.md)（AD 攻擊鏈）、[`../red-team/credential-attacks.md`](../red-team/credential-attacks.md)。本頁只做**深度**：把橫移賴以成立的協定**結構**與**為什麼可行**講清楚，並從封包/圖的視角看它、對應偵測。
>
> ⚠️ **僅限授權滲透測試、CTF 與自建實驗室。** 本頁刻意只給**原理與偵測/防禦**，不給可直接複製的攻擊配方——操作步驟在上述廣度頁的授權情境內。對未授權網域動手在台灣違反《刑法》妨害電腦使用罪。

## 0. 為什麼要懂「機制」而不只是跑工具

Rubeus、Impacket、BloodHound 幫你把攻擊自動化，但**偵測與防禦**要靠懂結構：知道 Kerberos 票據為何能離線爆、NTLM relay 為何成立、BloodHound 的「路徑」本質是什麼，才寫得出對的偵測規則、堵得對地方。

## 1. Kerberos 票據結構 / Why Kerberoasting works

Kerberos（port 88，訊息用 ASN.1 DER 編碼）的流程與金鑰歸屬是關鍵：

```
AS-REQ/AS-REP   取得 TGT（票授票據）——TGT 用 krbtgt 帳號金鑰加密，client 解不開
TGS-REQ/TGS-REP 拿 TGT 換某服務的 service ticket
AP-REQ          拿 service ticket 去存取服務
```

- **訊息型別**：AS-REQ=10、AS-REP=11、TGS-REQ=12、TGS-REP=13（封包裡看得到）。
- **加密型別 etype**：23=RC4-HMAC（弱、可快速離線爆）、17/18=AES128/256。
- **Kerberoasting 為何成立**：TGS-REP 裡的 service ticket **用該服務帳號的密碼衍生金鑰加密**。任何已認證使用者都能為任一 SPN（服務主體名稱）索取票據，拿到後**離線**爆破服務帳號弱密碼——不打 DC、不觸發登入失敗。RC4 票據尤其好爆。
- **AS-REP Roasting**：帳號關閉「預先驗證」時，AS-REP 的一段用使用者密碼金鑰加密，可離線爆。
- **偵測訊號**：事件 4768（TGT 請求）/4769（service ticket 請求）——異常數量、RC4(etype 23) 票據、單一帳號短時間索取大量 SPN。強化：服務帳號用 gMSA/強隨機密碼、強制 AES、honey SPN 當低誤報警報。

## 2. NTLM / NTLMSSP 結構 / Why relay works

NTLM 認證走三則 NTLMSSP 訊息（可封裝在 SMB、HTTP、LDAP 裡），每則以 magic `NTLMSSP\x00` 開頭，接 4-byte 訊息型別（小端）：

```
Type 1 NEGOTIATE   (client→server) 宣告能力
Type 2 CHALLENGE   (server→client) 含 8-byte server challenge（亂數 nonce）
Type 3 AUTHENTICATE(client→server) 含對 challenge 的 NTLM response（HMAC-MD5 衍生）
```

- **relay 為何成立**：NTLM response 綁的是 challenge，**沒綁「要存取哪個服務」**。若通道沒有簽章（SMB signing）或通道綁定（EPA），攻擊者可把受害者送來的 Type 3 原封轉給**另一個服務**當成自己認證——中繼（relay）。**coercion**（PetitPotam/Coercer）則是強迫一台機器主動來認證，製造可中繼的材料。
- **封包/結構視角**：抓到 NTLMSSP 就能讀出 domain、username、workstation（Type 3 的欄位是明文的 offset/length 結構）——這也是練習 net7 要你手剖的。
- **偵測/強化**：強制 SMB/LDAP signing、啟用 EPA、關閉 NTLM 改用 Kerberos、監看異常認證來源與機器帳號主動外連。

## 3. BloodHound：攻擊路徑是圖論問題

BloodHound 把 AD 建成一張**有向圖**：

- **節點**：User、Computer、Group、GPO、OU、Domain…
- **邊**：`MemberOf`、`AdminTo`、`HasSession`、`GenericAll`、`WriteDacl`、`AllowedToDelegate`… 每條邊代表「A 能對 B 做某事」。
- **攻擊＝可達性**：從「我已控的節點」沿邊找到「Domain Admin」的**最短路徑**。危險的往往不是明顯的管理權，而是一連串**弱 ACL/委派**串成的隱性提權鏈。
- 防禦同樣是圖問題：砍掉關鍵邊（過度授權的 ACL、不必要的本機管理、HasSession 曝險）就斷了路徑。這也是為什麼「定期跑 BloodHound 盤自家圖」是藍隊工作。

## 4. Pivoting / Tunneling 的封包視角

橫移到打不到的網段，靠把已控主機當跳板（細節見廣度頁）。從 wire 上看：

- **SOCKS 代理 + proxychains**：工具流量被包進一條對跳板的連線；對內網目標的掃描/連線全來自跳板 IP。
- **TUN 隧道（如 ligolo）**：攻擊機像多了一張內網網卡，封包經隧道轉送。
- **偵測訊號**：單一主機對**多個內部主機/埠**的連線扇出（掃描特徵）、非標準埠上的長時間加密連線、內部主機對外開反向通道、SMB/WinRM 橫向（服務建立事件 7045、`ADMIN$` 存取、遠端 `psexec`/`wmiexec` 特徵）。網段切割（east-west 防火牆）讓這類扇出一眼可見。

## 5. 偵測對應表 / Detection map

| 機制 | 關鍵訊號 | 強化 |
|---|---|---|
| Kerberoast | 4769、RC4 票據、SPN 請求爆量 | AES-only、gMSA、honey SPN |
| AS-REP roast | 4768 無預先驗證 | 關閉 DONT_REQUIRE_PREAUTH |
| NTLM relay/coercion | 缺 SMB signing、機器帳號異常外連、異常認證來源 | 強制 signing、EPA、關 NTLM |
| 橫移 pivot | 內部連線扇出、非標準埠長連線、7045/ADMIN$ | 網段切割、限制 SMB/WinRM |

偵測工程做法見 [`../blue-team/threat-hunting.md`](../blue-team/threat-hunting.md)、[`../blue-team/soc-siem.md`](../blue-team/soc-siem.md)。

## 做中學 / Practice

→ [`labs/README.md`](labs/README.md) 的 **net7**（防禦向）：從 pcap 手剖 NTLMSSP 的 Type 1/2/3 訊息，讀出 message type、server challenge 與 domain/user/workstation 欄位——理解 relay 為何成立，並練出「看到 NTLMSSP 就能拆」的能力。已驗證可解。

## 深入 / Go deeper

- [The Hacker Recipes — Kerberos / NTLM](https://www.thehacker.recipes/)、[SpecterOps BloodHound 文件](https://bloodhound.specterops.io/)。
- RFC 4120（Kerberos）、[MS-NLMP（NTLM 協定規格）](https://learn.microsoft.com/openspecs/windows_protocols/ms-nlmp/)。
- 偵測：[The DFIR Report](https://thedfirreport.com/)（真實入侵的橫移痕跡與時間線）。
