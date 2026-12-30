# Python practice: modules

A module is a Python file that can define reusable functions, classes, and constants.

Example project:

```text
temperature/
  __init__.py
  convert.py
  main.py
```

In `convert.py`:

```python
def celsius_to_fahrenheit(celsius: float) -> float:
    return celsius * 9 / 5 + 32
```

In `main.py`:

```python
from convert import celsius_to_fahrenheit

print(celsius_to_fahrenheit(20))
```

Keep executable startup code behind `if __name__ == "__main__":` so importing a module does not unexpectedly run the application.