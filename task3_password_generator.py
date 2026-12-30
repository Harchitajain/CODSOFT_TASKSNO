
import secrets
import string

print("===== PASSWORD GENERATOR =====")

length = int(input("Enter password length: "))

if length <= 0:
    print("Please enter a positive number.")

else:
    characters = string.ascii_letters + string.digits + string.punctuation

    password = ""

    for i in range(length):
        password += secrets.choice(characters)

    print("Your generated password is:", password)
