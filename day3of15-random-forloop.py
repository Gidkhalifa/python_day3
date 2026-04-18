import random
print("welcome to day 3 of 15. random gues from user")
print()
comp=random.randint(1,10)


for i in range(3):
    human=int(input("enter number between 1-10: "))
    attempt=i+1
    if human==comp:
        print(f" Eureka You got it in {attempt} attempts") 
        break
    elif human>comp:
        print(f" Too high. Attempts left: {3-attempt}")
        
    else :
        print(f" Too low. Attempts left: {3-attempt}")    
        
        
else:
    print("game over")         