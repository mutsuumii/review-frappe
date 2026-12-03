# Path traversal via unsanitized input
# CWE-22 | Severity: HIGH
# File: frappe/studio/export.py line 50

**Risk:** File path built from user input. Attacker reads/writes arbitrary files using ../ sequences.

**Fix:** Use os.path.realpath() and verify result starts with the expected base directory.
