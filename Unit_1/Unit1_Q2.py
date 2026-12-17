# Name: Shashank Sahu
# Unit: 1
# Question: 1.2
# Topic: Text Forensics & Password Policy Auditor
text = input("Enter a paragraph: ")


words = text.split()
sentences = text.count('.') + text.count('!') + text.count('?')

print("\n----- TEXT ANALYSIS REPORT -----")
print("Total Words:", len(words))
print("Total Sentences:", sentences)


uppercase = 0
lowercase = 0
digits = 0
special = 0
spaces = 0

for ch in text:

    if ch.isupper():
        uppercase += 1

    elif ch.islower():
        lowercase += 1

    elif ch.isdigit():
        digits += 1

    elif ch.isspace():
        spaces += 1

    else:
        special += 1

print("\n----- CHARACTER BREAKDOWN -----")
print("Uppercase:", uppercase)
print("Lowercase:", lowercase)
print("Digits:", digits)
print("Special Symbols:", special)
print("Spaces:", spaces)

# 3. Palindrome Words
print("\n----- PALINDROME WORDS -----")

for word in words:
    clean_word = word.lower().strip(".,!?;:")
    
    if len(clean_word) > 1 and clean_word == clean_word[::-1]:
        print(clean_word)

# 4. Reverse Words
print("\n----- REVERSED WORDS -----")

for word in words:
    print(word[::-1], end=" ")

print()

# 5. Masked Preview
print("\n----- MASKED PREVIEW -----")

masked_text = text

# Email masking example
if "@" in text:
    email = text.split()[0]

    if "@" in email:
        parts = email.split("@")
        if len(parts) == 2 and len(parts[0]) > 2:
            masked = parts[0][:2] + "****@" + parts[1]
            masked_text = masked_text.replace(email, masked)

print(masked_text)

# 6. Password Policy Auditor
password = input("\nEnter your password: ")

score = 0

if len(password) >= 10:
    score += 1

if any(ch.isupper() for ch in password) and any(ch.islower() for ch in password):
    score += 1

if any(ch.isdigit() for ch in password):
    score += 1

if any(not ch.isalnum() and not ch.isspace() for ch in password):
    score += 1

if " " not in password:
    score += 1

print("\n----- PASSWORD SECURITY REPORT -----")

print("Length >= 10:", len(password) >= 10)
print("Mixed Case:", any(ch.isupper() for ch in password) and any(ch.islower() for ch in password))
print("Contains Digit:", any(ch.isdigit() for ch in password))
print("Contains Symbol:", any(not ch.isalnum() and not ch.isspace() for ch in password))
print("No Spaces:", " " not in password)

print("Password Strength:", score, "/ 5")

if score == 5:
    print("Strong Password")
elif score >= 3:
    print("Medium Password")
else:
    print("Weak Password")