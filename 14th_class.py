#question 1
number=int(input("enter the numbeer you want"))
even=0
odd=0
for i in range((number+1)):
    if(i%2==0):
        even=even+i
        
    else:
        odd=odd+i

print(f"sum of all even number is {even}")
print(f"sum of all odd number is {odd}")



#question 2
n= int(input("enter the number = "))

for i in range(1,n+1):
    if i%3==0 and i%5==0:
        print(i)


#question 3
#print all the factors of a number:-

n= int(input("enter the number :- "))
for i in range(1,n+1):
    if(n%i==0):
        print(i)

n= int(input("enter the number :- "))
count=0
for i in range(1,n+1):
    if(n%i==0):
       count +=1

if(count==2):
    print("prime number")
else:
    print("not prime number")
