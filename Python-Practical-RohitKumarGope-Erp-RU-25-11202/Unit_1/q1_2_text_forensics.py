# Name: Rohit Kumar Gope
# Roll No: Erp-RU-25-11202
# Unit: 1
# Question: 1.2

import re


def analyze_text(text):
    words = re.findall(r"[A-Za-z0-9']+", text)
    sentences = [s for s in re.split(r"[.!?]+", text) if s.strip()]
    upper = sum(c.isupper() for c in text)
    lower = sum(c.islower() for c in text)
    digits = sum(c.isdigit() for c in text)
    spaces = sum(c.isspace() for c in text)
    special = len(text) - upper - lower - digits - spaces
    palins = sorted({w for w in words if len(w) > 1 and w.lower() == w.lower()[::-1]})
    reversed_words = [w[::-1] for w in words]
    return words, sentences, (upper, lower, digits, special, spaces), palins, reversed_words


def mask(text):
    def mask_email(m):
        e = m.group(0)
        user, domain = e.split("@")
        return user[:2] + "*" * (len(user) - 2) + "@" + domain

    def mask_phone(m):
        p = m.group(0)
        return "*" * (len(p) - 4) + p[-4:]

    text = re.sub(r"[\w.+-]+@[\w-]+\.[\w.]+", mask_email, text)
    return re.sub(r"\b\d{10}\b", mask_phone, text)


def password_score(pw):
    rules = {
        "Length >= 10": len(pw) >= 10,
        "Mixed case": any(c.isupper() for c in pw) and any(c.islower() for c in pw),
        "Has digit": any(c.isdigit() for c in pw),
        "Has symbol": any(not c.isalnum() and not c.isspace() for c in pw),
        "No spaces": " " not in pw,
    }
    return rules, sum(rules.values())


def main():
    text = input("Enter a multi-word paragraph: ")
    pw = input("Enter a candidate password: ")
    words, sents, (u, l, d, s, sp), palins, rev = analyze_text(text)
    print("\n===== TEXT FORENSICS REPORT =====")
    print(f"Words: {len(words)} | Sentences: {len(sents)}")
    print(f"Uppercase: {u} | Lowercase: {l} | Digits: {d} | Special: {s} | Spaces: {sp}")
    print("Palindrome words:", palins if palins else "None")
    print("Reversed words:", " ".join(rev))
    print("Masked preview:", mask(text))
    print("\n===== PASSWORD AUDIT =====")
    rules, score = password_score(pw)
    for name, ok in rules.items():
        print(f"  [{'PASS' if ok else 'FAIL'}] {name}")
    label = ["Very Weak", "Very Weak", "Weak", "Fair", "Strong", "Very Strong"][score]
    print(f"Strength score: {score}/5 ({label})")


if __name__ == "__main__":
    main()
