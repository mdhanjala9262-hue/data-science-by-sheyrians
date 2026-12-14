# a=int"enter the number you want = "))
# b=int(input("enter the number you want = "))

# hcf=1 #assume

# for i in range(1,a+1):
#     if a%i==0 and b%i==0:
#         hcf=i

# print(hcf)ks
"""
a=int(input("enter the nuber = "))
b=int(input("enter the number you WANT = "))

if(a>b):
    for i in range(1,a+1):
        if (a*i)%b==0:
            print(f"lcm is {a*i}")
            break
else:
    for i in range(1,b+1):
            if (b*i)%a==0:
                print(f"lcm is {b*i}")
                break
"""
"""
a=int(input("enter a number : "))

for i in range(1,(a//2)+1):
    if(a==(i*i)):
        print("it is a perfect square")
        break
else:
    print("it is not perfect square")

"""

#armstrong number

"""a= int(input("enter the number = "))
power= len(str(a))

sum=0
for i in str(a):
    sum +=int(i)**power
    if(a==sum):
        print("it is an armstrong")
        break
else:
    print("it is not armstrong number")
"""
#pelindrome
num=121
conv=str(num)
rev=conv[::-1]
if(int(rev)==num):
    print(" it is pelindrome")
else:
    print("it is not pelindrome")

