# Name: Nupur Sharma
# Roll Number: RU-25-10923
# Unit: 1
# Question Number: 1.2

import re
from collections import Counter

paragraph = input("Enter a multi-word paragraph: ")
password = input("Enter a candidate password: ")

words = re.findall(r"\b[\w']+\b", paragraph)
sentences = [s for s in re.split(r"[.!?]+", paragraph) if s.strip()]

print("\n--- TEXT FORENSICS REPORT ---")
print("Word count:", len(words))
print("Sentence count:", len(sentences))
print("Uppercase:", sum(ch.isupper() for ch in paragraph))
print("Lowercase:", sum(ch.islower() for ch in paragraph))
print("Digits:", sum(ch.isdigit() for ch in paragraph))
print("Special symbols:", sum(not ch.isalnum() and not ch.isspace() for ch in paragraph))
print("Spaces:", sum(ch.isspace() for ch in paragraph))

palindromes = [w for w in words if len(w) > 1 and w.lower() == w[::-1].lower()]
print("Palindrome words:", palindromes or "None")
print("Reversed words:", [w[::-1] for w in words])

email = re.search(r"[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}", paragraph)
phone = re.search(r"\b\d{10}\b", paragraph)
masked = paragraph
if email:
    masked = masked.replace(email.group(), email.group()[0] + "***@" + email.group().split("@")[1])
if phone:
    masked = masked.replace(phone.group(), "******" + phone.group()[-4:])
print("Masked preview:", masked[:200])

rules = [
    len(password) >= 10,
    any(c.islower() for c in password) and any(c.isupper() for c in password),
    any(c.isdigit() for c in password),
    any(not c.isalnum() and not c.isspace() for c in password),
    not any(c.isspace() for c in password)
]
labels = ["At least 10 characters", "Mixed uppercase/lowercase", "Contains a digit",
          "Contains a symbol", "Contains no spaces"]
print("\n--- PASSWORD AUDIT ---")
for label, passed in zip(labels, rules):
    print(("PASS" if passed else "FAIL") + " - " + label)
score = sum(rules)
print(f"Password strength: {score}/5")
