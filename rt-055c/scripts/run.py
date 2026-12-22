# IT-29-055 の再テスト用（撤回してよい）
from pathlib import Path

base = Path("/work") if Path("/work").is_dir() else Path.cwd()
(base / "result.txt").write_text("ok\n", encoding="utf-8")
print("ok")
