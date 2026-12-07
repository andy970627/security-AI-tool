# 容器與 Kubernetes 安全 / Container & K8s Security

> **僅限自有或授權的叢集與映像。** 見 [`../DISCLAIMER.md`](../DISCLAIMER.md)。

容器（Container，把應用與相依打包的輕量執行單元）與 Kubernetes（K8s，容器的調度平台）的攻擊面：脆弱映像、過寬的權限、暴露的 API server、可逃逸的容器設定。

## 工具 / Tools

| 工具 | 用途 | 連結 |
|---|---|---|
| **Trivy** | 映像/檔案系統/IaC/K8s 全面掃描（漏洞+設定） | [github](https://github.com/aquasecurity/trivy) |
| **Kubescape** | K8s 態勢與合規（NSA/CIS/MITRE） | [github](https://github.com/kubescape/kubescape) |
| **kube-bench** | 對照 CIS Kubernetes Benchmark | [github](https://github.com/aquasecurity/kube-bench) |
| **Peirates** | K8s 滲透/提權工具（授權限定） | [github](https://github.com/inguardians/peirates) |
| **Grype** | 容器映像漏洞掃描 | [github](https://github.com/anchore/grype) |

> ⚠️ **kube-hunter 已停止維護**（Aqua 封存），改用 **Trivy** 的 K8s 模式與 **Kubescape** 做叢集掃描。

## 常見弱點 / Common weaknesses

| 類別 | 例子 |
|---|---|
| 映像 | 已知 CVE、內嵌祕密、root 執行 |
| 容器設定 | `privileged: true`、掛載 docker.sock、hostPath 掛主機根 |
| RBAC | 過寬的 ServiceAccount、cluster-admin 濫發 |
| 暴露面 | 公開的 kube-apiserver / kubelet / dashboard、etcd 未加密 |
| 逃逸 | 從容器逃到節點（privileged、能力過多、核心漏洞） |

## SOP

```
1. 映像：Trivy/Grype 掃 CVE 與內嵌祕密，Trivy config 掃 Dockerfile/IaC
2. 叢集態勢：Kubescape scan（NSA/CIS framework），kube-bench 對 CIS
3. RBAC 審查：找 cluster-admin、可建 pod/exec 的 SA（等同節點權限）
4. 逃逸面：檢查 privileged、hostPath、docker.sock 掛載
5. 攻防驗證（授權）：Peirates 從一個 pod 嘗試列舉/提權
6. 修補：最小權限 RBAC、唯讀根檔系統、非 root、PodSecurity/Admission 控制
```

## 實驗室走查 / Lab walkthrough

- 用 **kind**（Kubernetes in Docker）在本機起一個叢集，故意佈一個 `privileged` pod：
  ```bash
  kind create cluster
  kubescape scan --enable-host-scan
  trivy k8s --report summary cluster
  ```
- 練法：在 kind 叢集跑 Kubescape 看紅燈，再從一個 privileged pod 嘗試讀宿主檔案（容器逃逸概念），然後收緊 RBAC 與 PodSecurity 再掃一次。
- 教學靶：**Kubernetes Goat**（刻意脆弱叢集）：[github](https://github.com/madhuakula/kubernetes-goat)。

## 深入 / Go deeper

- [HackTricks Cloud — Kubernetes](https://cloud.hacktricks.xyz/pentesting-cloud/kubernetes-security)
- [CIS Kubernetes Benchmark](https://www.cisecurity.org/benchmark/kubernetes)
