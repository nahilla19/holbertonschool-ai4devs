# Structured Bug Reports

These reports use the current files in `bug_snippets` and the validated versions in `bug_fixes`. The Task 1 AI debug log predates filename changes, so its Bug 2, 4, and 5 entries are matched by their behavior rather than their old filenames.

## Bug Report – `bug1.py`

- **File name:** `bug_snippets/bug1.py`
- **Summary:** The greeting program fails to start with a `SyntaxError`.
- **Root cause:** The `for guest in guests` loop header is missing the colon required by Python.
- **Resolution:** The AI suggested adding the colon. The validated `bug_fixes/bug1_fixed.py` uses `for guest in guests:`; no manual tweaks beyond the suggested fix were documented. The fixed program printed both greetings, and an empty guest list produced no output or error.
- **Lesson learned:** Check syntax and punctuation first when a program cannot be parsed, then test normal and empty inputs.

## Bug Report – `bug2.js`

- **File name:** `bug_snippets/bug2.js`
- **Summary:** A 25% discount on 80 produces `100.00` instead of `60.00`.
- **Root cause:** The function adds the calculated discount to the price rather than subtracting it.
- **Resolution:** The AI suggested subtracting the discount. In `bug_fixes/bug2_fixed.js`, the suggested logic was applied to the current JavaScript version with `return price - discount;`; this adaptation was documented as a manual tweak, with no additional behavior change. Validation returned `60.00` for the sample and `80` and `0` for 0% and 100% discounts.
- **Lesson learned:** Test calculations against known results and boundary percentages; verify that an arithmetic operation matches the intended business rule.

## Bug Report – `bug3.py`

- **File name:** `bug_snippets/bug3.py`
- **Summary:** An empty score list raises `ZeroDivisionError` instead of returning zero.
- **Root cause:** The score count is zero for an empty list, and the function divides the total by that count without a guard.
- **Resolution:** The AI suggested returning `0` when `count == 0` before division. `bug_fixes/bug3_fixed.py` implements that guard; no manual tweaks beyond the suggested fix were documented. Validation returned `0` for an empty list and `90.0` for `[80, 100]`.
- **Lesson learned:** Handle empty collections before dividing by their size, and test both empty and populated inputs.

## Bug Report – `bug4.java`

- **File name:** `bug_snippets/bug4.java`
- **Summary:** Three pages out of a goal of four produce `0.0` instead of `0.75`.
- **Root cause:** Both operands are integers, so Java truncates the result of `pagesRead / goal` before converting it to `double`.
- **Resolution:** The AI suggested casting an operand before division. `bug_fixes/bug4_fixed.java` uses `return (double) pagesRead / goal;`. The documented manual tweak renamed the public class from `bug4` to `bug4_fixed` to match the fixed filename and compile. Validation returned `0.75` for 3/4, and checked 0/4 and 4/4; a zero goal was not specified or tested.
- **Lesson learned:** Promote an operand before division when a fractional result is required, and verify boundary cases without assuming unspecified behavior.

## Bug Report – `bug5.js`

- **File name:** `bug_snippets/bug5.js`
- **Summary:** The sample counts one completed task instead of two.
- **Root cause:** The loop condition `i < total - 1` skips the last element, which is completed in the sample.
- **Resolution:** The AI suggested changing the condition to `i < total`. `bug_fixes/bug5_fixed.js` applies that change; no manual tweaks beyond the suggested fix were documented. Validation returned `2` for the sample and checked empty, single-item, and last-item-completed lists.
- **Lesson learned:** Check loop boundaries against every valid index, especially empty, single-element, and last-element cases.
