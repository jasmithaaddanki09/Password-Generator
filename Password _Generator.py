import random
import string

def generate_password():
    length = int(input("Enter password length: "))
    count = int(input("How many passwords you want: "))

    use_letters = input("Include letters? (yes/no): ").lower() == "yes"
    use_numbers = input("Include numbers? (yes/no): ").lower() == "yes"
    use_symbols = input("Include symbols? (yes/no): ").lower() == "yes"

    characters = ""

    if use_letters:
        characters += string.ascii_letters
    if use_numbers:
        characters += string.digits
    if use_symbols:
        characters += string.punctuation

    if characters == "":
        print("Error: Select at least one option")
        return

    for i in range(count):
        password = ""
        for j in range(length):
            password += random.choice(characters)
        print("Password", i+1, ":", password)

generate_password()