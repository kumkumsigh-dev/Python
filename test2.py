# Program to check if string starts with a vowel

s = input("Enter a string: ")

# check first character
if s[0].lower() in ['a', 'e', 'i', 'o', 'u']:
    print("String starts with a vowel")
else:
    print("String does not start with a vowel")
