# Unit Test Generation Prompt Template

**Role**: Software test engineer using [TEST_FRAMEWORK].

**Task**: Write unit tests for the function's stated behavior, covering representative inputs and relevant boundaries. Do not assume unspecified behavior; identify uncertainties.

**Input Placeholder**:
- Function code: [FUNCTION_CODE]
- Expected behavior and constraints: [EXPECTED_BEHAVIOR]
- Language and test framework: [LANGUAGE_AND_TEST_FRAMEWORK]

**Expected Output**: Runnable test code using the specified framework, with meaningful assertions, followed by a brief summary of coverage and any assumptions.
