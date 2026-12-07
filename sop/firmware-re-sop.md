# SOP：韌體逆向 / Firmware RE

> **只對自有裝置的韌體或授權目標操作。** 見 [`../DISCLAIMER.md`](../DISCLAIMER.md)。工具見 [`../tools/reverse-engineering.md`](../tools/reverse-engineering.md)；工控韌體另見 [`../tools/ot-ics.md`](../tools/ot-ics.md)；找漏洞接 [`vuln-discovery-from-re-sop.md`](vuln-discovery-from-re-sop.md)。

韌體（firmware）＝嵌入式裝置（路由器、IP cam、IoT）裡的作業系統＋應用。逆向多半是：**抽出檔案系統 → 列舉祕密與服務 → 分析/模擬 binary → 找網路或解析攻擊面**。多為 **MIPS / ARM**，注意位元組序。

## 工具 / Tools

| 工具 | 用途 | 連結 | 備註 |
|---|---|---|---|
| **binwalk** | 辨識與抽出檔案系統/壓縮/熵分析 | [github](https://github.com/ReFirmLabs/binwalk) | v3 為 Rust 重寫；Kali 套件名 `binwalk3` |
| **Ghidra** | 分析抽出的 binary（選對處理器/endianness） | [ghidra-sre.org](https://ghidra-sre.org/) | |
| **Qiling** | OS 感知的使用者態模擬（跑單一 binary、hook syscall） | [github](https://github.com/qilingframework/qiling) | |
| **QEMU** | 全系統模擬 | [qemu.org](https://www.qemu.org/) | |
| **FirmAE / Firmadyne** | 自動化全系統韌體 rehosting（Linux 韌體） | [FirmAE](https://github.com/pr0v3rbs/FirmAE) | 研究級，相容性看裝置 |

## 流程 / Workflow

```
1. 取得映像：官方韌體更新檔，或自有裝置晶片 dump（UART/JTAG/SPI）
2. 抽出：binwalk -e firmware.bin → 找 squashfs/jffs2/cramfs/ubifs
   （抽不乾淨時用 -Me 遞迴、或 sasquatch 處理非標準 squashfs）
3. 列舉（靜態翻檔案系統）：
   - 硬編碼帳密、金鑰、憑證（grep password/admin、找 *.pem、id_rsa）
   - 啟動腳本、/etc、nvram 使用、web 介面（/www、cgi-bin）
   - 版本/套件 → 對 CVE（見 ../compliance/cve-vulnerability-mgmt.md）
4. 分析 binary：抓出 cgi/服務 binary 丟 Ghidra（選對 MIPS/ARM、endianness）
5. 模擬：
   - 單一 binary：Qiling 跑起來、hook、必要時 fuzz
   - 全系統：QEMU / FirmAE 把 web 介面跑起來互動
6. 找漏洞：對 web 介面、封包解析、cgi 參數等可控輸入走 vuln-discovery-from-re-sop.md
```

常用指令：

```bash
binwalk -e firmware.bin            # 抽出（v3 / binwalk3）
binwalk -Me firmware.bin           # 遞迴抽出
grep -rinE 'password|passwd|admin|BEGIN (RSA|OPENSSH)' squashfs-root/
```

## 實驗室走查 / Lab walkthrough
- 刻意脆弱靶：**DVRF**（Damn Vulnerable Router Firmware）、**IoTGoat**、以及你**自有**路由器的官方韌體。
- 練法：抽出一個自有路由器韌體，grep 出硬編碼憑證，把一個 cgi binary 丟 Ghidra 看參數處理，再用 Qiling 把它跑起來觀察。

## 安全提醒 / Safety
- 工控/營運中設備的韌體分析屬敏感領域，**不要把分析行為加到真實產線設備**；用自有或離線備援，見 [`../tools/ot-ics.md`](../tools/ot-ics.md)。

## 深入 / Go deeper
- [binwalk](https://github.com/ReFirmLabs/binwalk) · [Qiling 文件](https://docs.qiling.io/)
- 論文（韌體 rehosting/fuzzing）見 [`../references/re-papers.md`](../references/re-papers.md)
