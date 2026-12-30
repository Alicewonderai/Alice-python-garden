# Python practice: unit tests

The built-in `unittest` module provides assertions and test discovery without installing dependencies.

```python
import unittest


def add_tax(price: float, rate: float) -> float:
    if price < 0 or rate < 0:
        raise ValueError("price and rate must be non-negative")
    return price * (1 + rate)


class AddTaxTests(unittest.TestCase):
    def test_applies_rate(self):
        self.assertAlmostEqual(add_tax(100, 0.1), 110)

    def test_rejects_negative_price(self):
        with self.assertRaises(ValueError):
            add_tax(-1, 0.1)


if __name__ == "__main__":
    unittest.main()
```

Run with `python -m unittest`. Add tests for zero rate and zero price.