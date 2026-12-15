#strong number
"""
n=int(input("enter the number = "))
m=n
sum=0

while(m>0):
    fact=1
    a=m%10
    for i in range(1,a+1):
        fact=fact*i
    m=m//10
    sum=sum+fact
if(n==sum):
    print(f"{n} is a strong number")
else:
    print(f"{n} is not strong number")
"""


#find all the digits that are prime in a number
"""n=int(input("enter the number = "))
m=n
while(m>0):
    a=m%10
    for i in range(2,a):
        if a%i==0:
            break
    else:
        print(a)
    m=m//10"""

#method2
"""n=int(input("enter the number = "))
while(n>0):
    z=n%10
    if(z==3 or z==5 or z==7 ):
        print(z)
    n=n//10
"""
#find the all the prime number in a range

n=int(input("enter the number = "))

for i in range(2,n+1):
    count=0
    for j in range(2,i//2+1):
        if i%j==0:
            count +=1
            break
    else:
        print(i)     
    
    

