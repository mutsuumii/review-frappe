# Code injection via eval()
# CWE-95 | Severity: CRITICAL
# File: studio/frontend/src/runtime/pages/pageScope.ts line 677

**Risk:** eval() with dynamic input runs arbitrary JavaScript.

**Fix:** Use JSON.parse() for data. Pass function references, not strings, to setTimeout.
