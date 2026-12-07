# 虛擬機與環境 / Virtualization & Lab

**所有攻擊/分析都在隔離的虛擬機裡做**，別污染主機。分析惡意程式時更要斷網或用 host-only 網路，並善用快照（snapshot）。

## Hypervisor（虛擬機平台）

| 工具 | 平台 | 連結 |
|---|---|---|
| **VirtualBox** | 跨平台、免費開源 | [virtualbox.org](https://www.virtualbox.org/) |
| **VMware Workstation / Fusion** | 跨平台（個人用免費） | [vmware.com](https://www.vmware.com/) |
| **QEMU / KVM** | Linux 原生、免費 | [qemu.org](https://www.qemu.org/) |
| **Hyper-V** | Windows 內建 | — |

## 攻擊用發行版 / Offensive distros

| 發行版 | 定位 | 連結 |
|---|---|---|
| **Kali Linux** | 最常見的滲透測試系統 | [kali.org](https://www.kali.org/) |
| **Parrot Security OS** | 輕量、注重隱私 | [parrotsec.org](https://www.parrotsec.org/) |
| **BlackArch** | Arch 基底、工具極多 | [blackarch.org](https://blackarch.org/) |

## 逆向 / 惡意程式分析環境

| 環境 | 用途 | 連結 |
|---|---|---|
| **FLARE-VM** | Windows 逆向/惡意分析工具包 | [github](https://github.com/mandiant/flare-vm) |
| **REMnux** | Linux 惡意程式分析發行版 | [remnux.org](https://remnux.org/) |

## 容器與可重現環境 / Containers & IaC

| 工具 | 用途 | 連結 |
|---|---|---|
| **Docker** | 跑靶機/服務、隔離練習 | [docker.com](https://www.docker.com/) |
| **Vagrant** | 用程式碼定義可重現 VM | [vagrantup.com](https://www.vagrantup.com/) |

## 最佳實務 / Best practices

1. **快照**：裝好乾淨系統先拍一張，弄壞就還原。
2. **網路隔離**：分析惡意程式用 host-only / 斷網；需要時用 [INetSim](https://www.inetsim.org/) 模擬網路服務。
3. **別在主機裝攻擊工具**，也別把靶機暴露到實體網路。
4. **資源**：逆向/pwn 給 2–4GB RAM 即可；跑多台靶機再加。

## 深入 / Go deeper

- [建立家用資安實驗室指南（搜尋 "home lab" + TryHackMe/HTB）]
- [SANS / malware analysis lab 設定文件](https://remnux.org/)
