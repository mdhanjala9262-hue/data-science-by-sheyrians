#find aall the strong number in a range

n=int(input("enter the number = "))

for i in range(1,n+1):
    sum=0
    a=i
    while(a>0):
        fact=1
        b=a%10
        for j in range(1,b+1):
            fact=fact*j
        a=a//10
        sum=sum+fact
    if(i==sum):
        print(f"{i} is a strong number")
    