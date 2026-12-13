import random
import string
charactters=string.ascii_letters+string.digits+string.punctuation+string.whitespace

password=""

for i in range(14):
    password+=random.choice(charactters)

print("Random Password :",password)