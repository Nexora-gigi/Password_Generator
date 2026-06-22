import random
import string

password_length = int(input("How long should the password be? "))

if password_length < 6:
    print("Password length must be at least 6 characters")
else:

    include_letters = input("Include letters? (y/n): ").lower() == 'y'
    include_numbers = input("Include numbers? (y/n): ").lower() == 'y'
    include_symbols = input("Include symbols? (y/n): ").lower() == 'y'

    characters = ""
    password_chars = []

    if include_letters:
        characters += string.ascii_letters
        password_chars.append(random.choice(string.ascii_lowercase))
        password_chars.append(random.choice(string.ascii_uppercase))

    if include_numbers:
        characters += string.digits
        password_chars.append(random.choice(string.digits))

    if include_symbols:
        characters += string.punctuation
        password_chars.append(random.choice(string.punctuation))

    if not characters:
        print("You must select at least one character type!")

    else:

        remaining_length = password_length - len(password_chars)
        for i in range(remaining_length):
            password_chars.append(random.choice(characters))


        random.shuffle(password_chars)

        password = "".join(password_chars)
        print("password:", password)
