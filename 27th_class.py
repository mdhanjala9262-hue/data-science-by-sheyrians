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

"""**3. Largest of Three** 

Write a function `largest(a, b, c)` that returns the largest of
 three numbers without using `max()`."""

def largest(a:int,b:int,c:int):
    small=-1
    if(a>b and a>c):
        print(f"the greater number is {a}")
    elif(b>a and b>c):
        print(f"the greater number is {b}")
    else:
        print(f"the greater number is {c}")
largest(50,70,60)

"""**4. Count the Vowels** 

Write a function `count_vowels(text)` that returns the number of vowels in a string.
 It should count both uppercase and lowercase letters."""

def count_vowels(text:str):
    sum=0
    for i in text:
        if i in "aeiouAEIOU":
            sum +=1
    return sum
print(count_vowels("hello iw are you i hope you are fine"))

"""**5. Remove Duplicates** 

Write a function `remove_duplicates(items)` that returns a new list without duplicates, keeping the original order."""

def remove_duplicates(items:list):
    removed=[]
    for i in items:
        if i not in removed:
            removed.append(i)
    return removed
print(remove_duplicates([1,4,3,1,8,60,121,8,1]))

"""Take a string as input and calculate the sum of all the digit
characters present in it.
Ignore letters, spaces and special characters.

Example:
Input: "a1b2c3"
Output: 6
(Explanation: 1 + 2 + 3 = 6)"""


n="hello25hgf87857"
sum=0
for i in n:
    if(i>="0" and i<="9"):
        sum += int(i)
print(sum)

"""Take a string as input and print the characters that are at
even positions (position 0, 2, 4, ...).
Use a counter variable to keep track of the position.
(Do not use slicing like text[::2])

Example:
Input: "PYTHON"
Output: P T O"""

# text="python"
# s= len(text)
# for i in range(s):
#     if(i%2==0):
#         print(text[i])