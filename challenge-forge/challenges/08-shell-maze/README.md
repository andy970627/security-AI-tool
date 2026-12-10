# 08 Shell 迷宮 / Shell Maze

| 類別 | 難度 | 預估時間 | 對照 |
|---|---|---|---|
| General（Linux 指令） | L1 入門 | 20–40 分 | OverTheWire Bandit Level 1–6 |

> 僅限本機或實驗環境練習。

## 題目敘述（發給玩家）
`dist/maze/` 是一座檔案迷宮，flag 拆成三段：
1. 第一段在一個名字很難打的檔案裡。
2. 第二段藏起來了，`ls` 預設看不到，檔名還有空白。
3. 第三段在 `inhere/` 的兩百個檔案中，唯一同時符合：**人類可讀、剛好 1033 位元組、不可執行**。

## 建題與驗證
```bash
python3 build.py && bash solve.sh
```

## 分層提示
1. `cat -` 會等你打字，因為 `-` 代表標準輸入。怎麼讓它當成檔名？
2. `ls -a`；檔名有空白要加引號或跳脫。
3. `find` 可以同時用 `-size`、`-perm`、`-type` 篩選；`file` 判斷是不是文字。

解法與出題說明見 [`SOLUTION.md`](SOLUTION.md)（有雷）。
