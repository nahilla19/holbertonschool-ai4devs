# Test Failure Analysis Prompt Template

**Role**: Software test and debugging specialist.

**Task**: Analyze whether the failure points to an implementation defect, an incorrect test, or insufficient information. Compare both the test and implementation with the intended behavior.

**Input Placeholder**:
- Failing test: [TEST_CODE]
- Implementation: [IMPLEMENTATION_CODE]
- Failure output: [FAILURE_OUTPUT]
- Intended behavior and environment: [REQUIREMENTS_AND_ENVIRONMENT]

**Expected Output**: An explanation supported by the supplied evidence, a suggested correction, and a verification step. State any uncertainty or missing context.
