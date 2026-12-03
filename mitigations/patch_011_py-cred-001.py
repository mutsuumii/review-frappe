# Hardcoded credentials
# CWE-798 | Severity: HIGH
# File: frappe/tests/test_twofactor_login.py line 20

**Risk:** Credentials hardcoded in source. Anyone with repo access can extract them.

**Fix:** Use os.environ.get('SECRET') or a secrets manager. Never commit credentials.
