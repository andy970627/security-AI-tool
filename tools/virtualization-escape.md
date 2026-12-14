# 虛擬化與沙箱逃逸 / Virtualization & Sandbox Escape

> **僅限自有環境研究。** 見 [`../DISCLAIMER.md`](../DISCLAIMER.md)。容器/K8s 見 [`../cloud/container-k8s.md`](../cloud/container-k8s.md)；分析環境見 [`virtualization.md`](virtualization.md)。

隔離是惡意程式分析與多租戶雲的根本假設。**逃逸**＝從 guest/容器突破到 host 或其他租戶，影響極大。

## 隔離層與逃逸面 / Isolation layers

| 層 | 逃逸面 |
|---|---|
| **容器** | 錯設（privileged、掛 docker.sock、CAP_SYS_ADMIN）、核心漏洞、runc/containerd CVE |
| **Hypervisor（VM）** | 虛擬裝置模擬漏洞（顯示卡/音效/USB）、共享記憶體、escape to host |
| **瀏覽器沙箱** | renderer RCE＋sandbox escape 串鏈 |
| **語言/應用沙箱** | seccomp/AppArmor 繞過、不安全反序列化 |

## 常見容器逃逸成因 / Common container-escape causes

- `--privileged` 或過多 capability。
- 掛載 host 的 `/var/run/docker.sock`（等於 host root）。
- 掛載 host 檔案系統、`hostPID/hostNetwork`。
- 老舊 runc/containerd 已知 CVE（及時更新）。

## 工具 / Tools

| 工具 | 用途 | 連結 |
|---|---|---|
| **deepce** | 容器逃逸列舉（授權/自有） | [github](https://github.com/stealthcopter/deepce) |
| **amicontained / CDK** | 偵測所在容器的限制 | [amicontained](https://github.com/genuinetools/amicontained)（⚠ 2020 後未更新） · [CDK](https://github.com/cdk-team/CDK)（持續維護，涵蓋 Docker/K8s/containerd） |
| **Falco** | 執行期異常偵測（防守） | [github](https://github.com/falcosecurity/falco) |

## SOP（自有環境）

```
1. 枚舉限制：amicontained/deepce 看 capability、掛載、namespace
2. 找錯設：privileged？掛 docker.sock？host 掛載？
3. 版本：runc/containerd/hypervisor 對照 CVE
4. 強化：非 root、drop capability、只讀 FS、seccomp/AppArmor、Pod Security
5. 偵測：Falco 規則抓逃逸行為（spawn shell、敏感掛載）
```

## 深入 / Go deeper

- [NCC Group – Container Security](https://www.nccgroup.com/)
- [Falco Rules](https://falco.org/docs/rules/)
