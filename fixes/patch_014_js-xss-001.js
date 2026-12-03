# DOM XSS via innerHTML
# CWE-79 | Severity: HIGH
# File: frappe/public/js/frappe/ui/components/stepper.js line 191

**Risk:** Setting innerHTML with user data allows script injection in other users' browsers.

**Fix:** Use textContent. If HTML is needed, sanitize with DOMPurify.sanitize() first.
