#while loop:


#sum of all digits:-
"""
sum=0
n=int(input("enter the number = "))
while(n>0):
    sum +=(n%10)
    n=n//10
print(sum)
"""

#print the number in reverse order

n=int(input("enter the number = "))
h=n
sum=0
while(h>0):
      a=h%10
      sum =sum*10+a
      h=h//10
if(n==sum):
    print(f" {sum} is pelindrome number")
else:
     print("it is not pelindrome number")
