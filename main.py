import random
import string

length = 10

letters = string.ascii_letters
digits = string.digits
symbols = "!@#$%"

characters = letters + digits + symbols

password = "".join(random.choice(characters) for i in range(length))

print("Generated Password:", password)