# Python practice: iterators and generators

An iterator produces values one at a time. A generator function uses `yield` to create an iterator without building the entire result up front.

```python
def countdown(start: int):
    while start > 0:
        yield start
        start -= 1


for number in countdown(3):
    print(number)
```

Output:

```text
3
2
1
```

## Practice
Write a generator that yields only the words longer than three characters from a sentence. Think about when streaming values is more memory-efficient than creating a list.