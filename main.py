import random
import string

pass_Len = 12
charValues = string.ascii_letters + string.digits + string.punctuation

password =  " "
for i in range(pass_Len):
    password += random.choice(charValues)

print("your random password is: ", password)