# guessing a number game using python
import random

# a=random.randint(1,10)
# attempt=0
# while(True):
#     n=int(input("enter the number you want to be guess = "))
#     if(a==n):
#         print(f"guessed number is {n}")
#         attempt +=1
#         print(f"it took {attempt} attempt to guess this ")
#         break
       
#     else:
#         attempt +=1
#         pass

# #2nd method
# secret=random.randint(1,100)
# attempt=0
# guess=None
# print("guess the number between 1 to 100")

# while(guess!=secret):
#     guess=int(input("enter the  number to guess = "))

#     if(guess<secret):
#         print("too low")
#     else:
#         print("too high")

# print("correct! you guessed")

score=0
guess=input("input your head or tail (h/t) = ")

while(guess==random.choice(["h","t"])):
    score +=1
    print("correct", score)
    guess=input("head or tail? (h/t) = ")
print("wrong ! game over", "final score", score)