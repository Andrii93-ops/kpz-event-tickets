"""Перевірка середовища розробки для репозиторію квитків."""

import sys
from pathlib import Path

if (sys.version_info.major, sys.version_info.minor) < (3, 12):
    print("Помилка: потрібен Python 3.12 або новіший.", file=sys.stderr)
    sys.exit(1)

print("Python 3.12+ підтверджено.")
required_files = [
    ".devcontainer/devcontainer.json",
    "README.md",
    ".gitignore",
    "LICENSE",
]

missing = [f for f in required_files if not Path(f).exists()]
if missing:
    print(f"Помилка: відсутні файли: {', '.join(missing)}", file=sys.stderr)
    sys.exit(1)

print("Обов'язкові файли на місці.")
readme_path = Path("README.md")
readme_text = readme_path.read_text(encoding="utf-8")

if len(readme_text.strip()) < 20:
    print("Помилка: README.md містить замало опису проєкту.", file=sys.stderr)
    sys.exit(1)

print("Опис у README.md перевірено.")
print("Середовище готове до роботи.")
