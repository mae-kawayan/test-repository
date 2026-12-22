"""IT-29 の確認用: 渡されたファイル（/work/files）を読み、名前・行数・中身を result.txt と標準出力へ書く。"""
from pathlib import Path

base = Path("/work") if Path("/work").is_dir() else Path.cwd()
lines = []
for path in sorted((base / "files").rglob("*")):
    if path.is_file():
        text = path.read_text(encoding="utf-8")
        lines.append(f"{path.relative_to(base)}: {len(text.splitlines())} lines")
        lines.append(text.rstrip("\n"))
report = "\n".join(lines) if lines else "no files"
(base / "result.txt").write_text(report + "\n", encoding="utf-8")
print(report)
