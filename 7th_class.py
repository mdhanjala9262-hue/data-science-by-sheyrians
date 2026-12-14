#assignment operator/shorthand operator:-
#(+=,-=,*=,/=,//=,%=,**=)

a=10
a +=10
a +=10
a +=20
print(a)
a -=10
print(a)
a %=10
print(a)

#comparison operator:-
#comparison operator result will always be in boolean
#(==,!=,<,>,<=,>=)

print(12==12.01) #false
print(12==12) #true
print(45!=44) #true
print(5<=4) #false
print(23!=23) #false 

#logical operator :-
#(and,or,not)
#all the comparison must be true, then only result wil be true
#if even a single comparison is false then whole result will be false
a=10
b=20
c=30
d=40
#and operator
print(c>b and c>a) #true
print(c>b and c>a and c>d) #false
#or operator
#out of all the comparison even if a single comparison 
#is true then the whole result will be true
print(12!=12 or 34>56 or 78!=78 or 2>1) #true
#not operator
#this operator convert true to false and false to true
print(12==12) #true
print(not 12==12) #false
print(not True) #false

#practice
print(())