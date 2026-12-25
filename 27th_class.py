#finding mean value in a list

l=[10,20,30,40]
n=len(l)
sum=0
for i in range(n):
    sum=sum+l[i]
print(sum)
print(f"mean is {sum/n}")

#removing duplicate
l=[1,2,2,3,1,4]
res=[]
for i in l:
    if i not in res:
        res.append(i)
print(res)

#**1.Greeting** 
#Write a function `greet(name)` that returns a greeting for the given name.

def greet(name:str):
    return f"hey mister {name}, i hope you are doing well"
a=greet("hanjla")
print(a)

"""**2. Even or Odd** 

Write a function `is_even(number)` that returns `True` if the number
 is even and `False` otherwise."""

def is_even(n:int):
    if(n%2==0):
        return "true"
    return "false"
print(is_even(23))