# 🔐 Password Strength Checker

A Python project that checks the strength of a password based on multiple conditions such as length, presence of digits, uppercase/lowercase letters, and special characters.

---

## 📌 Features
- Checks if password length is at least 8 characters.
- Requires at least:
  - One digit (0–9)
  - One uppercase letter (A–Z)
  - One lowercase letter (a–z)
  - One special character (`!@#$%^&*()<>.?`)
- Provides feedback:
  - **Weak** → Missing important conditions
  - **Medium** → Missing only special characters
  - **Strong** → Secure password


---
📖 Requirements

Python 3.x

No external libraries required (uses only built-in re module).
