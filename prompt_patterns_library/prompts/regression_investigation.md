# Regression Investigation Prompt Template

**Role**: Developer investigating a regression.

**Task**: Examine the recent changes against the previous behavior and current failure. Identify likely causes without presenting an unverified suspicion as a confirmed cause.

**Input Placeholder**:
- Recent diff: [CODE_DIFF]
- Previous behavior: [PREVIOUS_BEHAVIOR]
- Current failure and reproduction steps: [FAILURE_DETAILS]
- Relevant environment: [ENVIRONMENT]

**Expected Output**: Ranked suspect changes with reasoning and concrete steps or tests to verify each. Identify any missing information needed to narrow the cause.
