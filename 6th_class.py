#operator :-

#(+,-,*,/,//,%,**) these are arithmetic operators, these operators used between numbers
a=10
b=18
print(a+b)
print(b-a)
print(a*8)
print(13.2*5) #final answer will be in float
print(30/6)#basic division(/) will always give you answer in float
print(int(30/6)) # it will give the answer in integer
print(20//8) #this will always change your data in integer automatically

#% -> tthis operator will give you reminder
print(26%5)

#** -> this operator will give you answer in power
print(13**2)

#Question/ take input of 3 numbers - principle, rate , time 
#calculate their simple interest

p= int(input("enter the principle = "))
r=float(input("enter the rate = "))
t=int(input("enter the time in years = "))

si=(p*r*t)/100
ci=(p*((1+(r/100))**t))-p

print(f"your compound interest is {ci}")
print(f"your simple interest is {si}")