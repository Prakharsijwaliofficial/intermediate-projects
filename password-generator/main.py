# Password Generator
import random

print("Hi!! Welcome to our password generator")

length_of_pass = int(input("Enter the length (1 to 50) of password: "))

uppercase = input("Do you need uppercase letters? (y/n): ").lower()
uppercase = uppercase == "y"

lowercase = input("Do you need lowercase letters? (y/n): ").lower()
lowercase = lowercase == "y"

numbers = input("Do you need numbers? (y/n): ").lower()
numbers = numbers == "y"

symbols = input("Do you need symbols? (y/n): ").lower()
symbols = symbols == "y"

uppercase_list = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
lowercase_list = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
numbers_list = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols_list = ['~', '`', '!', '@', '#', '$', '%', '^', '&', '*', '(', ')', '_', '+', '-', '=', '{', '}', '[', ']', '|', '\\', ':', ';', '"', "'", '<', '>', ',', '.', '?', '/']


def password():
    # FIXED: These empty lists must sit inside the function to reset fresh every run
    pass_list = []
    pass_list_main = []

    if uppercase:
        for item in uppercase_list:
            pass_list.append(item)

    if lowercase:
        for item in lowercase_list:
            pass_list.append(item)

    if numbers:
        for item in numbers_list:
            pass_list.append(item)

    if symbols:
        for item in symbols_list:
            pass_list.append(item)

    if not pass_list:
        return "Error: Please select at least one character type."

    for i in range(length_of_pass):
        random_item = random.choice(pass_list)
        pass_list_main.append(random_item)

    random.shuffle(pass_list_main)

    password_string = "".join(pass_list_main)

    return password_string

print(f"Your password is {password()}")

