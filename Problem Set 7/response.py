from validator_collection import is_email, validators, checkers

user_input = input("What's your email address?: ")

if is_email(user_input):
    print("Valid")
else:
    print("Invalid")