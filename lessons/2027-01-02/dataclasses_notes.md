# Dataclasses: a tiny checklist

Use `@dataclass` when a class mainly stores related values.

- `frozen=True` prevents field reassignment after construction.
- `slots=True` can reduce per-instance overhead and prevents arbitrary attributes.
- Add validation in `__post_init__` for invariants.
- Use `default_factory` for mutable defaults such as lists and dictionaries.

Keep behavior-rich classes explicit; a dataclass is a convenience, not a design requirement.
