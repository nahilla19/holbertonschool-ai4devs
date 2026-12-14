# Error Diagnosis Prompt Template

**Role**: Debugging specialist for [LANGUAGE_OR_ENVIRONMENT].

**Task**: Diagnose the error using the code, message, and reproduction steps. Distinguish evidence from hypotheses and suggest how to verify the cause before applying a fix.

**Input Placeholder**:
- Language and environment: [LANGUAGE_OR_ENVIRONMENT]
- Relevant code: [CODE_BLOCK]
- Error message and traceback: [ERROR_MESSAGE]
- Steps to reproduce: [REPRODUCTION_STEPS]

**Expected Output**: The most likely cause with reasoning, a verification step, and a proposed fix. Mention alternative causes or missing information when relevant.
