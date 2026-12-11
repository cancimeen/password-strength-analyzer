"""
Password Strength Analyzer
Checks a password for length, complexity and common patterns.
"""

import re
import getpass

# Some very common passwords (attackers try these first)
COMMON_PASSWORDS = [
    "123456", "password", "123456789", "12345678", "12345",
    "qwerty", "abc123", "111111", "password1", "iloveyou",
    "admin", "welcome", "letmein", "monkey", "dragon",
]

# Simple patterns that make a password weak
WEAK_PATTERNS = [
    (r"(.)\1{2,}", "Same character repeats 3+ times (like 'aaa')"),
    (r"(012|123|234|345|456|567|678|789)", "Number sequence (like '123')"),
    (r"(abc|bcd|cde|def|xyz)", "Letter sequence (like 'abc')"),
    (r"(qwerty|asdf|zxcv)", "Keyboard pattern (like 'qwerty')"),
    (r"(19|20)\d{2}", "Looks like a year (like '1999' or '2024')"),
]


def analyze_password(password):
    score = 0
    tips = []

    # 1. Length
    if len(password) >= 16:
        score += 3
    elif len(password) >= 12:
        score += 2
    elif len(password) >= 8:
        score += 1
    else:
        tips.append("Use at least 12 characters.")

    # 2. Character types (regex)
    if re.search(r"[a-z]", password):
        score += 1
    else:
        tips.append("Add lowercase letters.")

    if re.search(r"[A-Z]", password):
        score += 1
    else:
        tips.append("Add uppercase letters.")

    if re.search(r"\d", password):
        score += 1
    else:
        tips.append("Add numbers.")

    if re.search(r"[^a-zA-Z0-9]", password):
        score += 1
    else:
        tips.append("Add symbols like ! @ # $.")

    # 3. Common password check
    if password.lower() in COMMON_PASSWORDS:
        return 0, "VERY WEAK", ["This is one of the most common passwords. Never use it."]

    # 4. Weak patterns
    for pattern, message in WEAK_PATTERNS:
        if re.search(pattern, password.lower()):
            score -= 1
            tips.append(message)

    score = max(score, 0)

    if score >= 6:
        level = "STRONG"
    elif score >= 4:
        level = "MEDIUM"
    elif score >= 2:
        level = "WEAK"
    else:
        level = "VERY WEAK"

    return score, level, tips


def main():
    print("=== Password Strength Analyzer ===")
    # getpass hides the password while you type
    password = getpass.getpass("Enter a password to test: ")

    score, level, tips = analyze_password(password)

    print(f"\nScore: {score}/7")
    print(f"Strength: {level}")

    if tips:
        print("\nHow to improve:")
        for tip in tips:
            print(f" - {tip}")
    else:
        print("\nGreat password!")


if __name__ == "__main__":
    main()
