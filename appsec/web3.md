# Web3 / 智能合約安全 / Smart Contract Security

> **僅限測試網、自有合約或授權審計。** 主網上未授權操作他人合約可涉竊盜等重罪。見 [`../DISCLAIMER.md`](../DISCLAIMER.md)。

智能合約一旦部署即不可改、且直接管錢，漏洞損失即時且公開。審計需求高，CTF 也有專門賽道（Paradigm CTF、Ethernaut）。

## 常見漏洞 / Common vulnerabilities

| 漏洞 | 說明 |
|---|---|
| **重入 Reentrancy** | 外部呼叫時狀態未先更新，被遞迴提款（The DAO 經典） |
| **整數溢位** | Solidity 0.8+ 預設檢查；舊版或 unchecked 區塊仍有風險 |
| **存取控制** | 關鍵函式缺 onlyOwner、初始化可被搶 |
| **預言機操縱** | 用可被瞬間操控的 DEX 價格當預言機 → 閃電貸攻擊 |
| **閃電貸 Flash loan** | 無抵押借巨額在同一交易內操縱市場 |
| **front-running / MEV** | 交易在 mempool 可見，被搶先/三明治夾擊 |
| **委派呼叫 delegatecall** | storage 佈局錯位、代理合約風險 |

## 工具 / Tools

| 工具 | 用途 | 連結 |
|---|---|---|
| **Slither** | 靜態分析（最常用） | [github](https://github.com/crytic/slither) |
| **Foundry** | 開發/測試/fuzzing 框架（Rust） | [github](https://github.com/foundry-rs/foundry) |
| **Echidna** | 屬性式 fuzzing | [github](https://github.com/crytic/echidna) |
| **Mythril** | 符號執行找漏洞 | [github](https://github.com/Consensys/mythril) |

## SOP（測試網/自有合約）

```
1. 靜態：slither . 一遍，看重入/存取控制/低階呼叫告警
2. 不變量：想清楚「永遠該成立的性質」（如總額守恆）
3. Fuzzing：Foundry invariant / Echidna 對性質亂打找反例
4. 符號：Mythril 對關鍵路徑跑
5. 練習：Ethernaut、Damn Vulnerable DeFi、Paradigm CTF（皆測試環境）
```

## 深入 / Go deeper

- [Ethernaut（OpenZeppelin 教學靶）](https://ethernaut.openzeppelin.com/)
- [Smart Contract Weakness Classification (SWC)](https://swcregistry.io/)
- [Foundry Book](https://book.getfoundry.sh/)
