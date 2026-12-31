"""A small validated study-session record."""

from dataclasses import dataclass

@dataclass(frozen=True)
class StudySession:
    topic: str
    minutes: int

    def __post_init__(self) -> None:
        if not self.topic.strip():
            raise ValueError("topic cannot be blank")
        if self.minutes <= 0:
            raise ValueError("minutes must be positive")

if __name__ == "__main__":
    session = StudySession("Python dataclasses", 25)
    print(f"Studied {session.topic} for {session.minutes} minutes.")