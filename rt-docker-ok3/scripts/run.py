from pathlib import Path

base = Path("/work") if Path("/work").is_dir() else Path.cwd()
(base / "result.txt").write_text("ok3\n", encoding="utf-8")
print("ok")

# IT-29-057 再テスト 2026-12-22
