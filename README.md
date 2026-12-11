# Password Strength Analyzer

A simple Python tool that checks how strong a password is.

## What it checks

- **Length** – short passwords are easy to crack.
- **Character types** – lowercase, uppercase, numbers and symbols.
- **Common passwords** – like `123456` or `password`.
- **Weak patterns** – like `aaa`, `123`, `qwerty` or a year like `1999`.

The tool gives a score from 0 to 7 and tips to make the password stronger.

## How to run

You only need Python 3. No extra packages.

```bash
python3 password_analyzer.py
```

## Example

```
=== Password Strength Analyzer ===
Enter a password to test:

Score: 2/7
Strength: WEAK

How to improve:
 - Add uppercase letters.
 - Add symbols like ! @ # $.
 - Number sequence (like '123')
```

## What I learned

- How to use **regex** in Python to find patterns in text.
- Why length matters more than complexity.
- How attackers use lists of common passwords (dictionary attacks).
- Why `getpass` is better than `input` for passwords.

## Future ideas

- Check against a bigger password list (like `rockyou.txt`).
- Estimate how long it takes to crack the password.
- Check if the password was in a data breach (Have I Been Pwned API).
