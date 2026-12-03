# Insecure deserialization
# CWE-502 | Severity: CRITICAL
# File: frappe/tests/test_document.py line 1371

**Risk:** Deserializing untrusted data with pickle or yaml.load. Attacker executes arbitrary code.

**Fix:** Use json for data, yaml.safe_load() for YAML. Never unpickle untrusted input.
