from collections.abc import Iterable, Iterator


def even_numbers(values: Iterable[int]) -> Iterator[int]:
    """Yield even values without building an intermediate list."""
    for value in values:
        if value % 2 == 0:
            yield value


def main() -> None:
    values = range(1, 11)
    print("Even numbers:", list(even_numbers(values)))


if __name__ == "__main__":
    main()
