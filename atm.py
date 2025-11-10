'''
1.Welcome to ICICI BANK
2.PIN NUMBER 5423
3.You have entered the valid pin
'''
print("Welcome to ICICI BANK")
pin_number = int(input("PIN NUMBER"))
if pin_number%2==0 and pin_number>=1000 and pin_number<=9999:
    print("You have entered the valid pin number")
else:
    print("You have entered the invalid pin number")

