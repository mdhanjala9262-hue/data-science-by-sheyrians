'''#find the largest number in a digit:-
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
print(5+"h")'''

#--------------------------------------------------------

"""### Q2. Exam Result Check

A teacher enters the marks of 10 students. A student who scores 40 or more passes.

Write a program to find how many students passed and how many failed.

**Sample input:** 35 78 40 22 90 55 39 41 60 28

**Sample output:** Passed = 6, Failed = 4

code:-
passed=0
failed=0
for i in range(10):
    marks=int(input("enter the marks of students = "))
    if(marks>=40):
        passed +=1
    else:
        failed +=1
print(f"total passed student is {passed}")
print(f"total failed student is {failed}") """

#---------------------------------------------

''' Q3. Daily Steps Tracker

A person records their steps for 7 days.

Write a program to find:

- The total steps
- The lowest steps recorded in a day
- The number of days with 6000 or more steps

**Sample input:** 5000 7200 6100 3000 8000 6000 4500

**Sample output:** Total = 39800, Lowest = 3000, Goal days = 4'''

lowest_day=10000000000
count=0
total=0

for i in range(1,8):
    steps=int(input(f"enter the number of steps of day {i} = "))
    total +=steps
    if(steps<lowest_day):
        lowest_day=steps
    elif(steps>=6000):
        count +=1
print(f"total steps is {total}")
print(f"the lowest steps recorded in a day is {lowest_day}")
print(f"number days with 6000 or more steps is {count}")
