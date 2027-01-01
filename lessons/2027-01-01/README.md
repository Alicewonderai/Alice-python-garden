# January 1 — Generators and lazy iteration

**Date:** 2027-01-01

A generator produces values one at a time instead of building an entire result list immediately. In Python, a function containing \`yield\` becomes a generator function. Calling it returns an iterator; each request for the next item resumes the function where it last paused.

## Example

Run the accompanying \`example.py\` file:

~~~bash
python lessons/2027-01-01/example.py
~~~

The example filters even numbers from a range. The generator does not create a second list of all matching values. The call to \`list()\` in the demonstration consumes the generator only so the output is easy to read.

## Why this matters

- Generators can process large inputs without holding every result in memory.
- They are useful for pipelines and streaming data.
- A generator is usually consumed as it is iterated; create a new one when another pass is needed.

## Practice challenge

Write a generator called \`positive_values\` that yields only positive numbers from an iterable. Try it with a list containing negative numbers, zero, and positive numbers.

## Reflection

What changes when you print the generator object instead of converting it to a list? Write down one situation where lazy iteration could save memory.
