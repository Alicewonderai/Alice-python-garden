"""Count words while keeping punctuation out of the keys."""
from collections import Counter
import re


def count_words(text: str) -> Counter[str]:
    return Counter(re.findall(r"[A-Za-z0-9']+", text.casefold()))


if __name__ == "__main__":
    sample = "Alice learns Python; Python helps Alice learn."
    for word, count in count_words(sample).most_common():
        print(f"{word}: {count}")
