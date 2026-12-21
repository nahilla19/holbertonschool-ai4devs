# Copilot Productivity Sprint — Benchmark Tasks

Use Python 3 and the same starter state, fixtures, and acceptance checks for both runs. Complete each task once without AI and once with Codex, starting fresh each time. Record elapsed time, lines of code, and acceptance checks passed for each run.

## Task 1 — Create an inventory product (25–30 minutes)

**Requirements:** In a starter Flask app, implement `POST /products` with in-memory storage keyed by SKU. Require a nonblank string `sku`, a nonblank string `name`, and a JSON number `price` of at least `0.01`. New products start with zero stock.

**Inputs:** JSON such as `{"sku":"P01","name":"Notebook","price":2.50}`.

**Outputs:** A JSON product with `sku`, `name`, `price`, and `stock` on success; a JSON error with an `error` field on failure.

**Acceptance Criteria:**
- A valid new SKU returns `201` with `stock: 0`.
- Missing or blank `name`, a string price, or a price below `0.01` returns `400` without adding a product.
- Reusing an existing SKU returns `409` and leaves the original product unchanged.

## Task 2 — Summarize stock from CSV (20–25 minutes)

**Requirements:** Write `summarize_stock(path)` to read a CSV with `sku` and `quantity` columns. Sum quantities for repeated SKUs. Skip rows with a blank SKU or a quantity that is not a nonnegative integer.

**Inputs:** A CSV path. Example rows after the header: `P01,4`, `P02,2`, `P01,3`, `P02,-1`, and `P03,abc`.

**Outputs:** A dictionary mapping SKUs to total quantities, such as `{"P01": 7, "P02": 2}` for the example.

**Acceptance Criteria:**
- The example returns exactly `{"P01": 7, "P02": 2}`.
- A header-only CSV returns `{}`.
- A row with a blank SKU is skipped; a valid row with quantity `0` is included.

## Task 3 — Calculate reorder quantities (15–20 minutes)

**Requirements:** Write `reorder_list(products)` to find products whose stock is below their reorder threshold. Calculate the units needed to reach the threshold and sort the result by SKU in ascending order. Do not modify the input.

**Inputs:** A list of product dictionaries, each with a unique string `sku` and nonnegative integers `stock` and `reorderThreshold`.

**Outputs:** A list of dictionaries with `sku` and `needed` fields.

**Acceptance Criteria:**
- Given P03 with stock 1 and threshold 4, P02 with stock 3 and threshold 3, and P01 with stock 2 and threshold 5, return `[{"sku":"P01","needed":3},{"sku":"P03","needed":3}]`.
- An empty list or a list with no products below threshold returns `[]`.
- The original list and its dictionaries remain unchanged.
