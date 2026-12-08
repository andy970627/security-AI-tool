# 系統強化 / System Hardening

> 防禦導向：縮小攻擊面的基本功。見 [`../DISCLAIMER.md`](../DISCLAIMER.md)。

強化＝關掉不需要的、收緊設定、對齊基準。用 **CIS Benchmarks** 或 **DISA STIG** 當可稽核的清單，別憑感覺。

## 強化對象 / What to harden

| 對象 | 重點 |
|---|---|
| **OS（Win/Linux）** | 移除不需服務、最小權限、稽核日誌、更新 |
| **帳號** | 停用預設帳號、強密碼策略、鎖定門檻 |
| **網路服務** | 關閉未用埠、停舊協定（SMBv1、TLS1.0） |
| **容器/K8s** | 非 root、只讀檔案系統、Pod Security（見 [`../cloud/container-k8s.md`](../cloud/container-k8s.md)） |
| **雲端** | 對齊 CIS cloud benchmark（見 [`../cloud/README.md`](../cloud/README.md)） |
| **應用** | 關 debug、移除預設頁/樣本、安全標頭 |

## 基準與量測 / Baselines & measurement

| 來源 | 說明 |
|---|---|
| **CIS Benchmarks** | 各平台逐項強化建議（免費 PDF） |
| **DISA STIG** | 美國國防部強化標準 |
| **CIS-CAT / OpenSCAP** | 自動掃描合規落差 |
| **kube-bench** | K8s 對 CIS 基準自評 |
| **Lynis** | Linux 主機稽核 |

## SOP（自有系統）

```
1. 選基準：對平台挑 CIS Level 1（營運相容）起步
2. 掃現況：OpenSCAP / CIS-CAT / Lynis 看落差
3. 分級修：先改高風險、低衝擊項；破壞相容的先測
4. 固化：把設定寫成 IaC/GPO/Ansible，避免漂移
5. 持續：定期重掃，對齊基準版本更新
```

## 工具 / Tools

| 工具 | 用途 | 連結 |
|---|---|---|
| **CIS Benchmarks** | 強化清單 | [cisecurity.org](https://www.cisecurity.org/cis-benchmarks) |
| **OpenSCAP** | 合規掃描 | [open-scap.org](https://www.open-scap.org/) |
| **Lynis** | Linux 稽核 | [github](https://github.com/CISOfy/lynis) |
| **kube-bench** | K8s CIS 自評 | [github](https://github.com/aquasecurity/kube-bench) |

## 深入 / Go deeper

- [CIS Benchmarks](https://www.cisecurity.org/cis-benchmarks)
- [DISA STIGs](https://public.cyber.mil/stigs/)
