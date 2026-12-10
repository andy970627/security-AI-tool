# 出題範本 / Challenge Template

複製一份 `challenges/NN-slug/`，照下面填。規則與驗收清單見 [`DESIGN-GUIDE.md`](DESIGN-GUIDE.md) 第 6 節。

## README.md（玩家看的）
```markdown
# NN 題名 / English Name

| 類別 | 難度 | 預估時間 | 對照 |
|---|---|---|---|
| Web / Pwn / Reverse / Crypto / Forensics / Misc / General | L1–L5 | xx 分 | 參考的平台題型 |

> 僅限本機或實驗環境練習。

## 題目敘述（發給玩家）
故事＋任務＋flag 格式。

## 發給玩家的檔案
- dist/...

## 建題與驗證
python3 build.py && python3 solve.py

## 分層提示
1. 方向
2. 工具或關鍵觀念
3. 幾乎是答案
```

## SOLUTION.md（有雷）
```markdown
## 解題 SOP
1. 偵查／辨識 2. 找破口 3. 利用 4. 取 flag 與驗證；每步附指令與「為什麼」

## 出題設計說明
- 考的技能
- 手法來源（對照哪個平台的哪類題）
- 出題做法與公平性設計
- 難度旋鈕
- 防禦對照
```

## build.py 骨架
```python
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "lib"))
from forge import make_flag, dist_dir, write_answer

flag = make_flag("slug")
d = dist_dir(Path(__file__).parent)
# ... 產生題目檔到 d ...
write_answer(d, flag)
```

## solve.py 規則
- 只用發給玩家的檔案（或服務網址），不能偷看 `dist/.answer` 或出題側檔案。
- 最後一行印出 flag；`run_all.sh` 會拿它和 `dist/.answer` 比對。
