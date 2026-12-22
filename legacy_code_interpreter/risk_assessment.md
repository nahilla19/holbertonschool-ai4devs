# Risk Assessment — Legacy CRM

This assessment is based on `codebase_overview.md`. Severity is estimated from the likely impact on the CRM; no specific code defects were verified.

| Risk | Severity | Potential impact | Recommended mitigation |
| --- | --- | --- | --- |
| Deprecated authentication library | High | Sign-in depends on a library that may no longer receive security fixes. | Document the current sign-in behavior, add regression tests, and plan a migration to a maintained library. |
| Unsupported MySQL 5.6 | High | The database no longer receives standard upstream security fixes, and future upgrades may introduce compatibility issues. | Verify that backups can be restored, then test an upgrade to a supported version in a staging environment. |
| No automated tests | High | Changes can break critical workflows without being detected before release. | Add regression tests for sign-in, customer search, and customer updates before refactoring. |
| High coupling between modules | Medium | A change in one module can cause unexpected behavior elsewhere. | Map dependencies and separate tightly connected modules in small, tested steps. |
| Mixed procedural and object-oriented PHP | Medium | Inconsistent structure makes it harder to find business rules and maintain them. | Agree on conventions for new code and move duplicated logic into shared functions or classes as it is touched. |

**Priority:** Start with upgrade planning for the authentication library and database. Add regression tests before changing either in production.