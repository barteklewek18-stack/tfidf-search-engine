import string
import random
import math
lett = string.ascii_lowercase
num = string.digits
special = string.punctuation

length= int(input("Enter the length of password: "))

# dzielimy dlugosc hasla na 3 czesci
len_lett= length//2
len_num= math.ceil(length//3)
len_spec= length - (len_lett + len_num)

password = []

def gen_password(leng,asc,upper=False):
   for i in range(leng):
    letter=random.choice(asc)
    if upper and random.randint(0,1):
        letter= letter.upper()
    password.append(letter)
   
#znaki
gen_password(len_lett, lett, upper=True)
# cyfry
gen_password(len_num, num)
# znaki specjalne
gen_password(len_spec, special)
random.shuffle(password)
print("".join(password))
