import random
print("welcome to day 3 of 15. random gues from user")
print()
com=random.randint(1,10)
user=int(input("guse a number between 1-10: "))

if user==com:
    print(f"congratulations the number is {user}")
    
elif user<com:
    print("number to low")   
    
else:
    print("number to high")     