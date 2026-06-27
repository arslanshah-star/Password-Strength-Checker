password = input("Enter Password: ")

score = 0

if len(password) >= 8:
    score += 1

if any(char.isupper() for char in password):
    score += 1

if any(char.isdigit() for char in password):
    score += 1

special = "!@#$%^&*"

if any(char in special for char in password):
    score += 1

if score <= 1:
    print("Weak Password")
elif score <= 3:
    print("Medium Password")
else:
    print("Strong Password")