import random

print("===== PASSWORD GENERATOR =====")

length = int(input("Enter the desired password length: "))

characters = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&*"

password = ""

for i in range(length):
    password = password + random.choice(characters)

print("\nGenerated Password:", password)