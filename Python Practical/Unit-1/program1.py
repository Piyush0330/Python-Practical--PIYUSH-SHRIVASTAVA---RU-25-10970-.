# Unit 1 - Question 1.2
# Text Forensics and Password Auditor

text = input("Enter a paragraph: ")
password = input("Enter a password: ")

words = text.split()
sentences = text.count('.') + text.count('!') + text.count('?')

upper = sum(c.isupper() for c in text)
lower = sum(c.islower() for c in text)
digits = sum(c.isdigit() for c in text)
spaces = sum(c.isspace() for c in text)
special = sum(not c.isalnum() and not c.isspace() for c in text)

print("\n--- TEXT REPORT ---")
print("Word Count:", len(words))
print("Sentence Count:", sentences)
print("Uppercase:", upper)
print("Lowercase:", lower)
print("Digits:", digits)
print("Special Symbols:", special)
print("Spaces:", spaces)

print("\nPalindrome Words:")
for word in words:
    w = word.strip(".,!?").lower()
    if len(w) > 1 and w == w[::-1]:
        print(w)

print("\nReversed Words:")
for word in words:
    print(word[::-1], end=" ")

print("\n\nMasked Preview:")
print(text[:3] + "*" * max(0, len(text)-3))

# Password checking
score = 0

if len(password) >= 10:
    score += 1
if any(c.isupper() for c in password) and any(c.islower() for c in password):
    score += 1
if any(c.isdigit() for c in password):
    score += 1
if any(not c.isalnum() and not c.isspace() for c in password):
    score += 1
if " " not in password:
    score += 1

print("\n--- PASSWORD REPORT ---")
print("Password Strength:", score, "/5")
