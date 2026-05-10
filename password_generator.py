import random
import string

def generate_password(min_length, numbers=True, special_characters = True):
    letters = string.ascii_letters
    digits = string.digits
    special = string.punctuation

    characters = letters
    if numbers:
        characters += digits
    if special_characters:
        characters += special
    
    pwd = ""
    criteria = False
    has_numbers = False
    has_special = False

    while not criteria or len(pwd) < min_length:
        new_char = random.choice(characters)
        pwd = pwd + new_char

        if new_char in digits:
            has_numbers = True
        elif new_char in special:
            has_special = True
        
        criteria = True
        if numbers:
            criteria = has_numbers
        if special_characters:
            criteria = criteria and has_special

    return pwd


min = int(input("minimum length for password: "))
nums = input("Do you want numbers? (T/F)")
sc = input("Do you want special characters: ")
if nums == "T":
    numsinput = True
else:
    numsinput = False
if sc == "T":
    scinput = True
else:
    scinput = False
pwd = generate_password(min,numsinput,scinput)
print(pwd)