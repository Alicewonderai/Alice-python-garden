#!/usr/bin/env python3
"""Create one dated, compile-ready daily lesson for this learning repository."""
from datetime import date
from pathlib import Path
import argparse

LESSONS = [["Variables and basic types","Python names refer to objects. Common built-in types include int, float, str, and bool.","age = 21\ntemperature = 24.5\nname = \"Alice\"\nprint(f\"{name} is {age}; temperature is {temperature:.1f} C\")","Add a Boolean variable named is_learning and include it in the output."],["Decisions with if and else","An if statement runs a block only when its condition is truthy. elif handles additional cases.","score = 78\nif score >= 90:\n    result = \"A\"\nelif score >= 50:\n    result = \"Pass\"\nelse:\n    result = \"Try again\"\nprint(result)","Add a distinction for scores from 80 through 89."],["Loops and range","A for loop iterates over items. range(stop) produces integers starting at zero and stopping before stop.","for number in range(1, 6):\n    print(f\"{number} squared = {number ** 2}\")","Print the multiples of 3 from 3 through 30."],["Writing functions","Use def to define a reusable function. Return sends a result back to the caller.","def square(value: int) -> int:\n    return value * value\n\nprint(square(6))","Write a typed function named cube that returns the cube of an integer."],["Lists and aggregation","Lists hold ordered collections. A loop can accumulate a total, while len gives the number of items.","scores = [82, 91, 76, 88]\naverage = sum(scores) / len(scores)\nprint(f\"Average: {average:.2f}\")","Find and print the highest score without using max()."],["Dictionaries","A dictionary maps unique keys to values. Use get when a key may be absent.","inventory = {\"notebook\": 4, \"pen\": 12}\nitem = \"pen\"\nquantity = inventory.get(item, 0)\nprint(f\"{item}: {quantity}\")","Add a new item, then print every item and its quantity."]]

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--date", default=date.today().isoformat())
    args = parser.parse_args()
    lesson_date = date.fromisoformat(args.date)
    title, explanation, example, challenge = LESSONS[lesson_date.toordinal() % len(LESSONS)]
    folder = Path("lessons") / args.date
    folder.mkdir(parents=True, exist_ok=True)
    source_path = folder / "example.py"
    notes_path = folder / "README.md"
    if source_path.exists() or notes_path.exists():
        raise SystemExit(f"Lesson already exists for {args.date}; refusing to overwrite it.")
    source_path.write_text(example + "\\n", encoding="utf-8")
    notes_path.write_text(
        f"# {title}\\n\\n**Date:** {args.date}\\n\\n{explanation}\\n\\n"
        f"## Example\\n\\nRun the accompanying `example.py` file.\\n\\n"
        f"## Practice challenge\\n\\n{challenge}\\n\\n"
        "## Reflection\\n\\nWrite down what you changed, what happened, and one question you still have.\\n",
        encoding="utf-8",
    )
    print(f"Created {folder}")

if __name__ == "__main__":
    main()
