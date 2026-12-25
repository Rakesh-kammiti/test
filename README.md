# Smart Shopping Cart
A deliberately defective Python fixture for automated code repair testing. Not for production use. Authentication uses dummy credentials only.

Run: `python main.py`

Tests: `python -m unittest -v`

Expected behavior: totals multiply price by quantity; discounts are percentages; empty average returns zero; nonpositive quantities are rejected without changing the cart; authentication requires an existing username and matching password; removing a missing product returns False.

Repair implementation rather than weakening tests. No external dependencies. Python 3.10+ recommended.
