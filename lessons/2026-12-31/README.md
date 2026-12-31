# December 31 — Dictionaries

A dictionary maps unique keys to values. It is useful when data should be looked up by a meaningful key rather than by numeric position.

~~~python
profile = {"name": "Alice", "language": "Python"}
profile["level"] = "learning"
print(profile["name"])
print(profile.get("timezone", "not set"))
~~~

Use get() when a missing key is expected. Use direct indexing when the key is required and a missing key should raise KeyError.

Practice: count how often each word appears in a sentence, then print the most common word.