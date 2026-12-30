# Python practice: comprehensions

A list comprehension builds a list from an iterable in a compact, readable way.

```python
numbers = [1, 2, 3, 4, 5, 6]
squares_of_evens = [number**2 for number in numbers if number % 2 == 0]
print(squares_of_evens)  # [4, 16, 36]
```

The equivalent loop is sometimes clearer when the logic is complex:

```python
squares_of_evens = []
for number in numbers:
    if number % 2 == 0:
        squares_of_evens.append(number**2)
```

## Practice
- Build a list of names longer than four characters.
- Use a dictionary comprehension to map each number to its square.
- Compare a list comprehension with a generator expression for a large sequence.