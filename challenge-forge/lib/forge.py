"""challenge-forge 共用小工具（只用 Python 標準函式庫）。

- make_flag(slug)：產生每次建題都不同的 flag（仿 picoCTF cmgr「每個實例獨立 flag」的反作弊做法）。
  可用環境變數 FLAG 指定固定值，方便重現。
- dist_dir(chal_dir)：建題產物一律放 <題目>/dist/（已被 .gitignore 排除，不進 repo）。
"""
import os
import secrets
from pathlib import Path

FLAG_PREFIX = "FORGE"


def make_flag(slug: str) -> str:
    if os.environ.get("FLAG"):
        return os.environ["FLAG"]
    return f"{FLAG_PREFIX}{{{slug}_{secrets.token_hex(4)}}}"


def dist_dir(chal_dir) -> Path:
    d = Path(chal_dir) / "dist"
    d.mkdir(parents=True, exist_ok=True)
    return d


def write_answer(d: Path, flag: str) -> None:
    """答案只給驗證腳本用：dist/.answer 不可發給解題者。"""
    (d / ".answer").write_text(flag + "\n")
