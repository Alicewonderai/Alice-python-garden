# 🐍 Alice's Python Garden

[![Daily lesson](https://github.com/Alicewonderai/Alice-python-garden/actions/workflows/daily-lesson.yml/badge.svg)](https://github.com/Alicewonderai/Alice-python-garden/actions/workflows/daily-lesson.yml)

A little learning lab for Python fundamentals, practical scripts, mini-projects, and notes. Each lesson is meant to be readable, runnable, and useful as a stepping stone.

## 🌷 Start here

- [Example lesson · 2 January 2027](lessons/2027-01-02/README.md)
- [Lesson archive](lessons/)
- [Practice exercises](practice/)

## Run an example

From the repository root:

~~~bash
python lessons/2027-01-02/example.py
~~~

## Run the lesson tests

~~~bash
PYTHONPYCACHEPREFIX=/tmp/alice-python-pycache python -m unittest discover -s lessons/2027-01-02 -p "test_*.py" -v
~~~

The scheduled workflow compiles the daily example, runs any lesson tests, and executes the example before publishing. Python bytecode is kept outside the repository.

## How this garden grows

- Small explanations before clever tricks.
- Examples that can be run independently.
- Tests for behavior that should stay correct.
- Notes about mistakes, trade-offs, and next questions.

This is a learning journal: the goal is steady understanding, not pretending every topic is mastered.
