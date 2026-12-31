import random
import string

print("================================")
print("       PASSWORD GENERATOR")
print("================================")


length = int(input("Enter the desired password length: "))


if length <= 0:
    print("Please enter a valid password length.")

else:
    
    characters = string.ascii_letters + string.digits + string.punctuation

    
    password = ''.join(random.choice(characters) for i in range(length))

    
    print("\nYour Generated Password is:")
    print(password)

    print("\nPassword generated successfully!")