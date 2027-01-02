# Portable paths with `pathlib`

Prefer `Path` over manually joining strings with `/` or `\\`.

```python
from pathlib import Path

project = Path(__file__).resolve().parent
notes = project / "notes" / "today.md"
notes.parent.mkdir(parents=True, exist_ok=True)
notes.write_text("A small step today.\n", encoding="utf-8")
```

Useful habits:
- Use `resolve()` when an absolute path is needed.
- Use `exists()` and `is_file()` before reading optional inputs.
- Specify text encoding explicitly.
- Avoid assuming the current working directory is the script directory.
