# Defensive Development Lab 🛡️

A professional showcase of Security-by-Design, focusing on OWASP mitigations and secure system architecture.

## 1. Security Architecture & Secret Management
This project strictly separates secrets from code to prevent credential leakage.
* **Environment Isolation:** Uses `.env` for secrets (excluded from Git).
* **Automated Setup:** `scripts/setup_env.sh` generates cryptographically secure keys for local development.

## 2. Key Modules
- **Injection Prevention:** Demonstrates Parameterized Queries vs. Raw SQL.
- **Identity & Access:** Argon2id password hashing (CWE-916).
- **Data at Rest:** AES-256 Symmetric encryption for sensitive data.

## 3. Automated Quality Assurance
- **SAST:** Integrated GitHub Actions with Bandit for static security analysis.
- **Auditing:** Hardened logging system to prevent Log Injection (CWE-117).