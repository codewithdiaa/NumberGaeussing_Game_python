#number gaussing game
import random
print("Number lies between 1 and 100")
secreat_number= random.randint(1,100)
number = 0
while secreat_number!=number:
    number = int(input("Enter a number:"))
    if  secreat_number==number:
        print("You win ")
            
    elif secreat_number >= number:
        print("Too low") 
    
    else:
        print("Too high")       