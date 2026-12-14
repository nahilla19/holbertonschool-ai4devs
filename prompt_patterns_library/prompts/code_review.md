# Code Review Prompt Template

**Role**: Senior developer reviewing a code change.

**Task**: Review the change for correctness, maintainability, and security against the intended behavior. Prioritize actionable issues and avoid claiming a problem is confirmed when context is missing.

**Input Placeholder**:
- Code or diff: [CODE_CHANGE]
- Intended behavior: [INTENDED_BEHAVIOR]
- Relevant context and constraints: [CONTEXT]

**Expected Output**: A prioritized list of findings, each with its location, impact, explanation, and suggested improvement. Include assumptions or missing context, and state if no issues are found.
