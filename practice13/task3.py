print("Naumchuk Vladyslava, IT-31")

import math
import shutil
import sys
from datetime import datetime
from pathlib import Path

usage = "usage: python3 task3.py [--dry-run] <dir>"
units = ["B", "KB", "MB", "GB"]


def human_size(size):
    if size < 1024:
        return f"{size:.1f} B"
    i = min(int(math.log(size, 1024)), len(units) - 1)
    return f"{size / 1024 ** i:.1f} {units[i]}"


def main():
    args = sys.argv[1:]
    dry_run = "--dry-run" in args
    args = [a for a in args if a != "--dry-run"]
    if len(args) != 1:
        print(usage)
        sys.exit(2)

    root = Path(args[0])
    if not root.is_dir():
        print(f"error: {root} is not a directory", file=sys.stderr)
        sys.exit(1)

    # лише файли верхнього рівня
    items = []
    for p in root.iterdir():
        if p.is_file():
            st = p.stat()
            items.append((p, st.st_size, datetime.fromtimestamp(st.st_mtime)))
    if not items:
        print("no files to organize")
        sys.exit(0)
    items.sort(key=lambda x: x[2])            # від найстарішого

    plan = [(p, size, mtime, root / mtime.strftime("%Y-%m") / p.name)
            for p, size, mtime in items]

    lines = []
    for p, size, mtime, dst in plan:
        line = (f"{p.name:<22}{human_size(size):>10}  "
                f"{mtime:%d.%m.%Y %H:%M}  -> {dst.parent.name}/")
        lines.append(line)
        print(line)
    folders = {dst.parent for *_, dst in plan}
    summary = f"{len(plan)} files, {len(folders)} folders"

    if dry_run:
        print(summary + " (dry run, nothing moved)")
        sys.exit(0)

    # спочатку перевіряємо всі файли, потім переміщуємо
    for *_, dst in plan:
        if dst.exists():
            print(f"error: {dst} already exists, nothing was moved", file=sys.stderr)
            sys.exit(1)

    for p, _, _, dst in plan:
        dst.parent.mkdir(exist_ok=True)
        shutil.move(str(p), str(dst))
    print(summary)

    now = datetime.now()
    reports = Path(__file__).parent / "reports"
    reports.mkdir(exist_ok=True)
    report = reports / f"organize_{now:%Y%m%d_%H%M}.txt"
    report.write_text(
        f"Organize report {now:%d.%m.%Y %H:%M}\nDirectory: {root}\n\n"
        + "\n".join(lines) + f"\n{summary}\n", encoding="utf-8")
    print(f"report saved to: reports/{report.name}")


if __name__ == "__main__":
    main()