# Bug Descriptions

Run the commands below from `prompting_debug_assistant/bug_snippets`.
Each example is a standalone toy program with an intentional bug.

## Bug 1 – `bug1.py`

- **Intended behavior:** Print a greeting for each guest.
- **Issue type:** Syntax error.
- **Reproduction:** Run `python3 bug1.py`. Python reports a `SyntaxError` before printing the greetings.

## Bug 2 – `bug2.py`

- **Intended behavior:** Apply a 25% discount to a price of 80 and print `60.00`.
- **Issue type:** Logic error.
- **Reproduction:** Run `python3 bug2.py`. It prints `100.00` instead.

## Bug 3 – `bug3.py`

- **Intended behavior:** Print the average score, or zero when the list is empty.
- **Issue type:** Runtime exception.
- **Reproduction:** Run `python3 bug3.py`. The empty list causes a `ZeroDivisionError`.

## Bug 4 – `bug4.js`

- **Intended behavior:** Count all completed tasks; the sample has two.
- **Issue type:** Off-by-one loop error.
- **Reproduction:** Run `node bug4.js`. It prints `1` instead of `2`.

## Bug 5 – `Bug5.java`

- **Intended behavior:** Print the fraction of the reading goal completed; three out of four pages is `0.75`.
- **Issue type:** Data type misuse (integer division).
- **Reproduction:** Run `javac Bug5.java && java Bug5`. It prints `0.0` instead of `0.75`.
