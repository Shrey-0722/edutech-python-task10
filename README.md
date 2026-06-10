# Edutech Solution Python Internship

# Task 10: Regular Expressions

This project demonstrates Python Regular Expressions (Regex) to validate string formats such as email addresses and phone numbers.

## Features:
- Email Validation
- Phone Number Validation
- Pattern Matching using `re` module

## Files:
- `main.py`
- `README.md`
- `image.png`

---

## Code:
### `main.py`
```python
import re

# Test data
email = "shreygamit@gmail.com"
phone = "9876532522"

# Regular Expression Patterns
email_pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
phone_pattern = r"^[0-9]{10}$"

# Email validation
if re.match(email_pattern, email):
    print("Valid Email")
else:
    print("Invalid Email")

# Phone validation
if re.match(phone_pattern, phone):
    print("Valid Phone Number")
else:
    print("Invalid Phone Number")
```

---

## Output:
```text
Valid Email
Valid Phone Number
```

![Output Screenshot](image.png)

---

## 📖 Deliverables

### 1. What is a raw string?
A raw string is written with an `r` prefix before the string (e.g., `r"D:\py"` or `r"\n"`). 
In Python, raw strings treat backslashes (`\`) as literal characters rather than escape characters. 

**Example:**
* Standard String: `print("Hello\nWorld")` -> prints Hello and World on separate lines.
* Raw String: `print(r"Hello\nWorld")` -> prints `Hello\nWorld` as-is.

This is highly useful in regular expressions because regex patterns make heavy use of backslashes (e.g., `\d`, `\w`, `\s`).

### 2. `re.search()` vs `re.match()`

| Feature | `re.match()` | `re.search()` |
| :--- | :--- | :--- |
| **Search Range** | Checks for a match only at the **beginning** of the string. | Checks for a match **anywhere** in the string. |
| **Example** | `re.match(r"gmail", "shreygamit@gmail.com")` returns `None`. | `re.search(r"gmail", "shreygamit@gmail.com")` returns a match object. |
| **Usage** | Best for validating complete input formats (e.g., ensuring a string is exactly an email). | Best for finding substrings or extracting specific information from a text. |

---

## 💬 Interview Questions: Mastering String Manipulation

### Q1: Why are strings in Python immutable, and how do you efficiently concatenate many strings?
**A:** Strings are immutable for security, optimization, and memory efficiency (allowing string interning where identical strings share memory). Since modifying a string creates a new copy, concatenating many strings in a loop using `+` is inefficient ($O(n^2)$ time complexity). The most efficient way is to collect the string segments in a list and join them using `"".join(list)`.

### Q2: What is the difference between `find()` and `index()` methods in Python strings?
**A:** Both methods return the lowest index where a substring is found. The difference lies in error handling:
* `find()` returns `-1` if the substring is not found.
* `index()` raises a `ValueError` exception if the substring is not found.

### Q3: How does string slicing work in Python? Give an example of reversing a string.
**A:** String slicing syntax is `string[start:end:step]`. 
* `start` is the starting index (inclusive).
* `end` is the ending index (exclusive).
* `step` determines the increment step.
To reverse a string in Python, we can use a step of `-1` without specifying start or end indices:
```python
original = "regex"
reversed_str = original[::-1]  # Output: "xeger"
```

---

## Final Outcome

| Deliverable | Status |
| :--- | :--- |
| Email Validation | ✅ Complete |
| Phone Number Validation | ✅ Complete |
| What is a raw string? | ✅ Complete |
| `re.search` vs `re.match` | ✅ Complete |
| `main.py` implementation | ✅ Complete |
| `README.md` documentation | ✅ Complete |

---
**Author:** Shrey
