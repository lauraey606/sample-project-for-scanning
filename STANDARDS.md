# Production Readiness Standards (PLACEHOLDER)

These are placeholder standards for prototyping. Replace with real standards when available.

---

## 1. Documentation Requirements

| Rule ID | Rule | Severity |
|---------|------|----------|
| DOC-001 | README.md must exist | Critical |
| DOC-002 | README must have: Overview, Installation, Usage, Contributing, License sections | High |
| DOC-003 | CONTRIBUTING.md must exist | Medium |
| DOC-004 | LICENSE file must exist | High |
| DOC-005 | API documentation must exist (if applicable) | Medium |

---

## 2. Security Requirements

| Rule ID | Rule | Severity |
|---------|------|----------|
| SEC-001 | No hardcoded credentials in source code | Critical |
| SEC-002 | No API keys in config files | Critical |
| SEC-003 | No passwords in plain text | Critical |
| SEC-004 | .env.example must exist (template for env vars) | High |
| SEC-005 | .gitignore must exclude .env files | Critical |
| SEC-006 | No PII (personal data, SSN, etc.) in repository | Critical |

---

## 3. Configuration Requirements

| Rule ID | Rule | Severity |
|---------|------|----------|
| CFG-001 | Environment variables for all secrets | Critical |
| CFG-002 | Separate config for dev/staging/prod | High |
| CFG-003 | No debug=true in production config | High |

---

## 4. Dependency Management

| Rule ID | Rule | Severity |
|---------|------|----------|
| DEP-001 | requirements.txt OR package.json must exist | Critical |
| DEP-002 | Dependencies must have pinned versions | High |
| DEP-003 | No known vulnerable dependencies | Critical |

---

## 5. Testing Requirements

| Rule ID | Rule | Severity |
|---------|------|----------|
| TST-001 | tests/ folder must exist | High |
| TST-002 | Test coverage > 70% | Medium |
| TST-003 | CI pipeline must run tests | High |

---

## 6. CI/CD Requirements

| Rule ID | Rule | Severity |
|---------|------|----------|
| CIC-001 | .github/workflows/ OR CI config must exist | High |
| CIC-002 | Automated deployment pipeline defined | Medium |
| CIC-003 | Branch protection on main/master | High |

---

## 7. Data Handling

| Rule ID | Rule | Severity |
|---------|------|----------|
| DAT-001 | No real customer data in repo | Critical |
| DAT-002 | Sample data must be clearly fake | High |
| DAT-003 | Data folder must have .gitkeep only (no actual data) | High |

---

## Severity Levels

- **Critical**: Must fix before ANY deployment
- **High**: Must fix before production
- **Medium**: Should fix, but won't block deployment
- **Low**: Nice to have
