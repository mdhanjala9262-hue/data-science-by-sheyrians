#midnight class 1st
# unit= int(input("enter the unit you want "))

# if unit<=100:
#     bill=unit*5
# elif unit<=200:
#     bill=unit*7
# else:
#     bill=unit*10

# #check discount

# if bill>2000:
#     discount=bill*10/100
# else:
#     discount=0
# print(bill)
# print(f"total dicount :{discount}")
# print(f"total bill after dicount :{bill-discount}")



# #question:- print n natural number     
# n=int(input("enter the number :- "))

# for i in range(1,n+1):
#     print(i)

# #question reverse the numbers
# n=int(input("enter the number you wnat"))

# for i in range(n,0,-1):
#     print(i)

# n= int(input("enter the number of table you want to print :-"))

# for i in range(1,11):
#     print(f"{n}x{i}={n*i}")

#question:-

# n=int(input("enter the number you want = "))
# sum=0
# for i in range(1,n+1):
#     sum=sum+i

# print(f"your sum till {n} is {sum}")

#question:-

n= int(input("enter the number"))

factorial=1
for i in range(1,n+1):
    factorial=factorial*i

print(factorial)