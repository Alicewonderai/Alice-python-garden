# Python practice: exceptions

Handle expected failures close to the operation that can fail. Catch specific exception types instead of hiding every error with a bare `except`.

```python
def read_age(raw_value: str) -> int | None:
    try:
        age = int(raw_value)
    except ValueError:
        print("Please enter a whole number.")
        return None

    if age < 0:
        print("Age cannot be negative.")
        return None
    return age


if __name__ == "__main__":
    print(read_age("21"))
    print(read_age("twenty"))
```

## Practice
Try empty input, a decimal string, and a negative number. Decide which cases are conversion errors and which are valid integers that fail your domain rule.