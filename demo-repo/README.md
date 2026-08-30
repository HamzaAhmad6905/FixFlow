# FixFlow Demo Repository

A deliberately small checkout service used to demonstrate FixFlow's issue-to-proof workflow.

## Demo issue #142
Discount must be applied before tax. The current implementation calculates tax from the full subtotal, then subtracts the discount.

Expected: `checkout(100, 10, 10) == 99`
Current: `checkout(100, 10, 10) == 100`

The regression test in `test_checkout.py` is intentionally failing on this branch.
