# Prompt Use Cases

## Code Quality

- **Refactoring**
  - **Goal**: Improve readability and maintainability without changing behavior.
  - **Input**: Source code, its purpose, and any constraints.
  - **Output**: Refactored code with a brief explanation of the changes.

- **Style Enforcement**
  - **Goal**: Make naming and formatting consistent with a style guide.
  - **Input**: A code block and the project's style rules.
  - **Output**: Revised code and a summary of style changes.

- **Code Review**
  - **Goal**: Identify potential maintainability, correctness, and security issues.
  - **Input**: A code change and its intended behavior.
  - **Output**: Prioritized findings with explanations and suggested improvements.

## Debugging

- **Error Diagnosis**
  - **Goal**: Find the likely cause of an error.
  - **Input**: The relevant code, error message, and steps to reproduce it.
  - **Output**: A likely cause, reasoning, and a proposed fix.

- **Unexpected Output**
  - **Goal**: Explain why actual behavior differs from expected behavior.
  - **Input**: Code, sample input, expected output, and actual output.
  - **Output**: An explanation of the discrepancy and corrected code.

- **Regression Investigation**
  - **Goal**: Locate a change that may have introduced a failure.
  - **Input**: A recent code diff, previous behavior, and current failure details.
  - **Output**: Suspected changes and steps to verify the cause.

## Documentation

- **Function Documentation**
  - **Goal**: Explain how to use a function.
  - **Input**: The function's code, parameters, and known constraints.
  - **Output**: A docstring describing its purpose, arguments, return value, and errors.

- **README Creation**
  - **Goal**: Help users set up and run a project.
  - **Input**: Project structure, dependencies, setup steps, and usage examples.
  - **Output**: A README with installation and usage instructions.

- **Code Explanation**
  - **Goal**: Make unfamiliar code easier to understand.
  - **Input**: A code snippet and the intended audience's experience level.
  - **Output**: A clear explanation of the code's flow and key decisions.

## Testing

- **Unit Test Generation**
  - **Goal**: Check that a function behaves as intended.
  - **Input**: Function code, expected behavior, and the test framework.
  - **Output**: Unit tests covering representative inputs and expected results.

- **Edge Case Identification**
  - **Goal**: Find boundary conditions and unusual inputs worth testing.
  - **Input**: A function's requirements and input constraints.
  - **Output**: A list of edge cases with expected behavior for each.

- **Test Failure Analysis**
  - **Goal**: Determine whether a failing test reveals a code defect or an incorrect test.
  - **Input**: The failing test, implementation, and failure output.
  - **Output**: An explanation of the failure and a suggested correction.
