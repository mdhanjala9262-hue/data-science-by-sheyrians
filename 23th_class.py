#find the largest number in a digit:-
n=int(input("enter the number = "))
greater=0
while(n>0):
    a=n%10
    if(a>greater):
        greater=a
    n=n//10
print(greater) 

#replace space with hyphen method 1:-
n=input("enter the number = ")
size=len(n)
print(size)
final=""
for i in range(size):
    if n[i]==" ":
        final=final+"-"
    else:
        final=final+n[i]
print(final)

#replace space with hyphen method 2:-
n=input("enter the number = ")
result=""
for char in n:
    if char ==" ":
        result=result+"-"
    else:
        result=result+char
print(result)
print(5+"h")