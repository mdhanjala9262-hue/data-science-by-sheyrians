#offline class part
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

#online class practice

'''## Q2. Exam Result Check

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
print(f"total failed student is {failed}") '''

#---------------------------------------------

''' Q3. Daily Steps Tracker

A person records their steps for 7 days.

Write a program to find:

- The total steps
- The lowest steps recorded in a day
- The number of days with 6000 or more steps

**Sample input:** 5000 7200 6100 3000 8000 6000 4500

**Sample output:** Total = 39800, Lowest = 3000, Goal days = 4

code:-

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
print(f"number days with 6000 or more steps is {count}")'''

#---------------------------------------------------


'''### Q4. Petrol Pump Sales

At a petrol pump, the litres of petrol filled by each vehicle are entered. Entries continue until the user enters `-1`.

Write a program to find:

- The number of vehicles
- The total litres of petrol sold
- The number of vehicles that filled more than 20 litres

**Sample input:** 10 25 30 5 20 -1

**Sample output:** Vehicles = 5, Total = 90 litres, More than 20 litres = 2
code:-
vehicles_no=0
petrol_sold=0
litres_20=0
n=float(input("enter the number of litres of petrol you filled = "))
while(n>=0):
    vehicles_no +=1
    petrol_sold +=n
    if(n>20):
        litres_20 +=1
    n=float(input("enter the number of litres of petrol you filled = "))
    
print(f"the number of vehicles are = {vehicles_no}")
print(f"the total numbers of petrol sold = {petrol_sold}")
print(f"the number of vehicles that filled more than 20 litres = {litres_20}")'''


#-------------------------------------------------------

''' ### Q5. Quiz Result

A quiz has 10 questions. For each question, enter `C` for Correct or `W` for Wrong.

Calculate the percentage and display whether the student passes (60% or more) or fails.

**Sample input:** C W C C W C C C W C

**Sample output:** Score = 70%, Pass

correct=0
wrong=0
for i in range(1,11):
    result=(input(f"enter the {i} person result = "))
    if(result in "cC"):
        correct +=1
    elif(result in "wW"):
        wrong +=1
percentage=(correct/10)*100
if(percentage>=70):
    print(f"score = {percentage}, passed")
else:
    print(f"score = {percentage}, failed")
'''

#-------------------------------------------------------------

'''### Q6. Daily Water Intake Goal

A person needs to drink 3000 ml of water in a day. Each time they drink, they enter the amount in ml. The loop continues until the total reaches 3000 ml or more.

Write a program to find:

- How many times they drank water
- The total amount of water consumed
- Print "Goal Achieved" at the end

**Sample input:** 500 600 700 800 600

**Sample output:** Times = 5, Total = 3200 ml, Goal Achieved'''

times=0
total=0

while(total<=3000):
    n=int(input("enter the amount of water you had = "))
    times +=1
    total +=n
    
print(f"the person drink {times} times ")
print(f"the total amount of water consumed is = {total}")
print(f"the goal is successfully achieved")

