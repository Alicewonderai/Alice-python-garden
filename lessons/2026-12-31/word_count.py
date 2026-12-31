"""Count words in a sentence using a dictionary."""

def count_words(sentence: str) -> dict[str, int]:
    counts: dict[str, int] = {}
    for word in sentence.lower().split():
        cleaned = word.strip(".,!?;:")
        if cleaned:
            counts[cleaned] = counts.get(cleaned, 0) + 1
    return counts

if __name__ == "__main__":
    sample = "Learn a little, learn a lot!"
    for word, count in sorted(count_words(sample).items()):
        print(f"{word}: {count}")