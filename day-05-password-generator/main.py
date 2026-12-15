import random
import string

def ask_yes_no(question):
    while True:
        answer = input(question + " (y/n): ").lower().strip()
        if answer in ("y", "n"):
            return answer == "y"
        print("Please type y or n.")

def get_length():
    while True:
        try:
            length = int(input("Password length (4-64): "))
        except ValueError:
            print("Please enter a whole number.")
            continue
        if 4 <= length <= 64:
            return length
        print("Length must be between 4 and 64.")

def build_password(length, use_upper, use_digits, use_symbols):
    pools = [string.ascii_lowercase]
    if use_upper:
        pools.append(string.ascii_uppercase)
    if use_digits:
        pools.append(string.digits)
    if use_symbols:
        pools.append("!@#$%^&*()-_=+?")

    # Guarantee at least one character from each chosen type
    password = [random.choice(pool) for pool in pools]

    # Fill the rest from all chosen characters combined
    all_chars = "".join(pools)
    while len(password) < length:
        password.append(random.choice(all_chars))

    random.shuffle(password)
    return "".join(password)

print("Password Generator")

length = get_length()
use_upper = ask_yes_no("Include uppercase letters?")
use_digits = ask_yes_no("Include numbers?")
use_symbols = ask_yes_no("Include symbols?")

print("\nYour password:", build_password(length, use_upper, use_digits, use_symbols))