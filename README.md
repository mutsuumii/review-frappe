# Security audit: frappe/frappe

Date: 2026-12-03 | Auditor: [mutsuumii](https://github.com/mutsuumii)

## Summary

Found 14 issue(s): 10 critical, 4 high.

## Findings

### 1. [CRITICAL] Insecure deserialization

**CWE-502** | `frappe/tests/test_document.py` line 1061

Deserializing untrusted data with pickle or yaml.load. Attacker executes arbitrary code.

```
unpickled_instance = pickle.loads(pickled_data)
```

**Fix:** Use json for data, yaml.safe_load() for YAML. Never unpickle untrusted input.
---

### 2. [CRITICAL] Insecure deserialization

**CWE-502** | `frappe/tests/test_document.py` line 1371

Deserializing untrusted data with pickle or yaml.load. Attacker executes arbitrary code.

```
unpickled = pickle.loads(pickle.dumps(guest))
```

**Fix:** Use json for data, yaml.safe_load() for YAML. Never unpickle untrusted input.
---

### 3. [CRITICAL] Insecure deserialization

**CWE-502** | `frappe/tests/test_document.py` line 1382

Deserializing untrusted data with pickle or yaml.load. Attacker executes arbitrary code.

```
unpickled = pickle.loads(pickle.dumps(guest))
```

**Fix:** Use json for data, yaml.safe_load() for YAML. Never unpickle untrusted input.
---

### 4. [CRITICAL] Insecure deserialization

**CWE-502** | `frappe/tests/test_document.py` line 1390

Deserializing untrusted data with pickle or yaml.load. Attacker executes arbitrary code.

```
unpickled = pickle.loads(data)
```

**Fix:** Use json for data, yaml.safe_load() for YAML. Never unpickle untrusted input.
---

### 5. [CRITICAL] Code injection via eval()

**CWE-95** | `studio/frontend/src/runtime/pages/pageScope.ts` line 280

eval() with dynamic input runs arbitrary JavaScript.

```
const transformFn = new Function(
```

**Fix:** Use JSON.parse() for data. Pass function references, not strings, to setTimeout.
---

### 6. [CRITICAL] Code injection via eval()

**CWE-95** | `studio/frontend/src/runtime/pages/pageScope.ts` line 618

eval() with dynamic input runs arbitrary JavaScript.

```
const func = new Function('context', `
```

**Fix:** Use JSON.parse() for data. Pass function references, not strings, to setTimeout.
---

### 7. [CRITICAL] Code injection via eval()

**CWE-95** | `studio/frontend/src/runtime/pages/pageScope.ts` line 646

eval() with dynamic input runs arbitrary JavaScript.

```
const fn = new Function(
```

**Fix:** Use JSON.parse() for data. Pass function references, not strings, to setTimeout.
---

### 8. [CRITICAL] Code injection via eval()

**CWE-95** | `studio/frontend/src/runtime/pages/pageScope.ts` line 677

eval() with dynamic input runs arbitrary JavaScript.

```
const scriptFunction = new Function("context", scriptToExecute);
```

**Fix:** Use JSON.parse() for data. Pass function references, not strings, to setTimeout.
---

### 9. [CRITICAL] Code injection via eval()

**CWE-95** | `studio/frontend/src/runtime/pages/pageScope.ts` line 700

eval() with dynamic input runs arbitrary JavaScript.

```
const successFn = new Function(
```

**Fix:** Use JSON.parse() for data. Pass function references, not strings, to setTimeout.
---

### 10. [CRITICAL] Code injection via eval()

**CWE-95** | `studio/frontend/src/runtime/pages/pageScope.ts` line 729

eval() with dynamic input runs arbitrary JavaScript.

```
const errorFn = new Function(
```

**Fix:** Use JSON.parse() for data. Pass function references, not strings, to setTimeout.
---

### 11. [HIGH] Hardcoded credentials

**CWE-798** | `frappe/tests/test_twofactor_login.py` line 20

Credentials hardcoded in source. Anyone with repo access can extract them.

```
password = "TwoFactor-login-43A1W"
```

**Fix:** Use os.environ.get('SECRET') or a secrets manager. Never commit credentials.
---

### 12. [HIGH] Path traversal via unsanitized input

**CWE-22** | `frappe/studio/export.py` line 33

File path built from user input. Attacker reads/writes arbitrary files using ../ sequences.

```
with open(path, "w+") as txtfile:
```

**Fix:** Use os.path.realpath() and verify result starts with the expected base directory.
---

### 13. [HIGH] Path traversal via unsanitized input

**CWE-22** | `frappe/studio/export.py` line 50

File path built from user input. Attacker reads/writes arbitrary files using ../ sequences.

```
with open(path, "w+") as codefile:
```

**Fix:** Use os.path.realpath() and verify result starts with the expected base directory.
---

### 14. [HIGH] DOM XSS via innerHTML

**CWE-79** | `frappe/public/js/frappe/ui/components/stepper.js` line 191

Setting innerHTML with user data allows script injection in other users' browsers.

```
marker.innerHTML = frappe.utils.icon(icon_name, "sm", "", "", "", true);
```

**Fix:** Use textContent. If HTML is needed, sanitize with DOMPurify.sanitize() first.
---
