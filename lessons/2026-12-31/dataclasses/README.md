# Python lesson: dataclasses

A dataclass can generate common methods such as __init__ and __repr__ for classes primarily used to store data.

~~~python
from dataclasses import dataclass

@dataclass
class StudySession:
    topic: str
    minutes: int

session = StudySession("Dictionaries", 25)
print(session)
~~~

Dataclasses do not automatically validate every value. Add explicit validation when your application has rules.

Practice: add a completed boolean field and write a function that totals the minutes from a list of sessions.