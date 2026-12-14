# Reflection on AI-Assisted Debugging

## Introduction

This project used an AI debugging assistant to analyze five small programs with syntax, logic, runtime, type, and loop errors. The debugging log recorded diagnoses and proposed fixes; the validation notes recorded tests of the corrected versions; and the bug reports connected each problem to its cause and resolution. Together, they show how AI can speed up diagnosis while leaving verification and decisions to the developer.

## Easiest and hardest bugs

The missing colon in `bug1.py` was the clearest bug for the AI to solve. Python identified a syntax error at the loop header, and adding the colon directly addressed it. The corrected program printed both greetings and handled an empty guest list without an error.

The Java integer division bug in `bug4.java` was harder to reason about: the program ran, but three divided by four became `0.0` rather than `0.75`. Understanding the result required noticing that integer division happens before conversion to `double`. Casting an operand before division corrected the sample. This is a relative assessment of the reasoning involved, not a claim that the log recorded the AI struggling: it documented a direct diagnosis for each bug.

The off-by-one error in `bug5.js` also shows why a plausible running program can still be wrong. Its loop skipped the last task; the last-item-completed test made that boundary visible.

## Trust and human judgment

I would treat AI suggestions as hypotheses rather than guarantees. The proposed changes matched the tested cases: for example, the discount fix returned `60.00` for a 25% discount on 80 and the expected values at 0% and 100%. The empty-score guard returned zero for an empty list and `90.0` for `[80, 100]`. Those results support the fixes for the cases tested, but they do not establish correctness for every possible input.

Human judgment mattered in matching the older log entries to the current snippets by behavior, since several filenames had changed. The discount logic also had to be applied to the current JavaScript version, and the Java fixed class was renamed to match its filename so it would compile. Choosing expected behavior matters too: returning zero for an empty score list followed the stated requirement. A zero reading goal was not specified or tested, so its behavior should not be assumed.

## Real-world lessons

AI is useful for producing explanations and candidate repairs quickly, especially when the error and expected behavior are supplied. Real debugging still requires understanding the code and requirements, testing normal and boundary cases, and checking whether the fix fits the actual environment. A passing sample is evidence, not proof; developers remain responsible for unresolved cases and for deciding whether a change is safe to use.
