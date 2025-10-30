#whether a character entered by user is a vowel or consonant
n=str(input("Enter a character: "))
if n in ('a','e','i','o','u',):
    print(n,"is a vowel")
else:
    print(n,"is a consonant")