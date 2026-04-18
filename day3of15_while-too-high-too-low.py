import random
print("welcom to day 3 in python")
print()
#generat a random no for comp
comp=random.randint(1,10)
counter=1
attempt=3

#while loop
while counter<4:
    person=int(input("enter number 1-10: "))
    if person==comp:
        print(f" Eureka You got it in  attempts{attempt-counter}") 
        break 
    elif person >comp:
        print(f" Too high. Attempts left:{attempt-counter} ")  
        counter +=1
    else:
        print(f" Too low. Attempts left: {attempt-counter}")  
        counter+=1  
             
             
else:
    print("game over")             
    