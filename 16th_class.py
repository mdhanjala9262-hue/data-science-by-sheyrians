# prime or not
# number= int(input("enter the number = "))

# for i in range(2,((number//2)+1)):
#     if number%i==0:
#         print("it is not prime number")
#         break
# else:
#     print("it is prime number")

#hcf
# n=int(input("enter the 1st number = "))
# m=int(input("enter the 2nd number = "))
# s=0

# if(n<m):
#     for i in range(n,0,-1):
#         if n%i==0 and m%i==0:
#             print(f"hcf is {i}")
#             break
# else:
#     for i in range(m,0,-1):
#         if n%i==0 and m%i==0:
#             print(f"hcf is {i}")
#             break

#lcm of 2 numbers:

n=int(input("enter the 1st number = "))
m=int(input("enter the 2nd number = "))

if (n>m):
    for i in range(1,m+1):
        if n*i % m==0:
            print(f"lcm is {n*i}")
            break
else:
    for i in range(1,m+1):
            if n*i % m==0:
                print(f"lcm is {n*i}")
    

