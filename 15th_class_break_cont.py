# n=int(input("enter the number you want = "))
# sum=0
# for i in range(1,n//2+1):
#     if (n%i==0):
#         sum +=i
#         print(i)

# print(f"{sum} is your sum")

#question perfect numbers:

# n=int(input("enter the number you want = "))
# sum=0
# for i in range(1,n//2+1):
#     if (n%i==0):
#         sum +=i
#         print(i)

# if(n==sum):
#     print(f" {n} it is a perfect number")
# else:
#     print(f"{n} it is not perfect numbers")

#--------------------------------------------------------
#break, continue, else:-

#prime number question

#1st method
n=int(input("enter the number you want = "))
for i in range(1,n):
    if(i>1):
        if(n%i==0):
            print("it is not prime number")
            break
else:
    print("it is prime number")

#2nd method

count =0
n=int(input("enter the number you want = "))
for i in range(1,n):
    if(n%i==0):
        count +=1
if count>2:
    print("it is not prime")
else:
    print("it is prime number")