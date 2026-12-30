# Python practice: reading and writing files

Use a context manager so the file is closed even if an error occurs.

```python
from pathlib import Path

journal = Path("journal.txt")
journal.write_text("A small step every day.\n", encoding="utf-8")

text = journal.read_text(encoding="utf-8")
print(text, end="")
```

For larger files, iterate line by line rather than loading everything into memory:

```python
with Path("journal.txt").open(encoding="utf-8") as file:
    for line_number, line in enumerate(file, start=1):
        print(line_number, line.rstrip())
```

## Practice
Add a second entry, confirm it persists, and handle the case where the file does not exist.