# Fix Validation

The five corrected files are based on the current snippets in `../bug_snippets`.
The Task 1 log predates filename changes: its Bug 2, 4, and 5 names no
longer match the current snippets, so the current source and descriptions
were used to identify the corresponding fixes.

Tests were run locally with Python 3, `javac`/`java`, and JavaScriptCore
(`jsc`). Because Node.js was not installed, the JavaScript tests supplied
`var console = {log: print};` before the unchanged fixed program code.
The extra function checks used assertions for Bugs 2–5 and a call that
printed a marker after the empty-list check for Bug 1. Outputs below are
actual observed results.

## Bug 1 – `bug1_fixed.py`

- **Fix:** Add the missing colon to the `for` loop.
- **Input:** Run the program with guests `Maya` and `Leo`.
- **Expected output:** `Hello, Maya!` then `Hello, Leo!` on separate lines.
- **Actual output:** `Hello, Maya!` then `Hello, Leo!` on separate lines.
- **Input:** Call `greet_guests([])`.
- **Expected output:** No greetings and no error.
- **Actual output:** No greetings and no error; the following marker printed `empty: no greetings`.
- **Manual tweaks:** None beyond the suggested fix.

## Bug 2 – `bug2_fixed.js`

- **Fix:** Subtract the discount instead of adding it.
- **Input:** Run the program with price `80` and discount `25%`.
- **Expected output:** `Discounted price: 60.00`.
- **Actual output:** `Discounted price: 60.00`.
- **Input:** Call `discountedPrice(80, 0)` and `discountedPrice(80, 100)`.
- **Expected output:** `80` and `0`.
- **Actual output:** `80` and `0`.
- **Manual tweaks:** Applied the suggested logic to the current JavaScript version; no additional behavior change.

## Bug 3 – `bug3_fixed.py`

- **Fix:** Return `0` when the count is zero, before dividing.
- **Input:** Run the program with `scores = []`.
- **Expected output:** `Average score: 0`.
- **Actual output:** `Average score: 0`.
- **Input:** Call `average_score([])` and `average_score([80, 100])`.
- **Expected output:** `0` and `90.0`.
- **Actual output:** `0` and `90.0`.
- **Manual tweaks:** None beyond the suggested fix.

## Bug 4 – `bug4_fixed.java`

- **Fix:** Cast `pagesRead` to `double` before division.
- **Input:** Run the program with `pagesRead = 3` and `goal = 4`.
- **Expected output:** `Pages read: 3 of 4`, `Pages remaining: 1`, and `Fraction complete: 0.75`, each on its own line.
- **Actual output:** `Pages read: 3 of 4`, `Pages remaining: 1`, and `Fraction complete: 0.75`, each on its own line.
- **Input:** Call `completionFraction` with `(0, 4)`, `(4, 4)`, and `(3, 4)`.
- **Expected output:** `0.0`, `1.0`, and `0.75`.
- **Actual output:** `0.0`, `1.0`, and `0.75`.
- **Manual tweaks:** Renamed the public class from `bug4` to `bug4_fixed` so it matches the required fixed filename and compiles. A zero goal was not specified or tested.

## Bug 5 – `bug5_fixed.js`

- **Fix:** Change the loop condition from `i < total - 1` to `i < total`.
- **Input:** Run the program with tasks marked `[true, false, true]`.
- **Expected output:** `Completed tasks: 2`.
- **Actual output:** `Completed tasks: 2`.
- **Input:** Call `countCompleted` with an empty list, one completed task, and two tasks with only the last completed.
- **Expected output:** `0`, `1`, and `1`.
- **Actual output:** `0`, `1`, and `1`.
- **Manual tweaks:** None beyond the suggested fix.
