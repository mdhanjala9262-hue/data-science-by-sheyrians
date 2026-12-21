'''
def brother(name):
    print(f"hello your name is {name}")

brother("hanjla")
brother("shoaib")

#parameter and arguments:-

def addition(a,b,c):
    print(f"your three number sum is {a+b+c}")
#addition(12) #error(because we need to give two more arguments)
addition(12,4,4) #you can have multiple arguments and parameters

#types of arguments/parameters:-

#1) positional argunments

def info(name,age,numbers,email):
    print(f"your name is {name}")
    print(f"your age  is {age}")
    print(f"your numbers is {numbers}")
    print(f"your email is {email}")

#situation1 -> you have to provide age before names
#for this situation you have default arguments
info(age=23,name="hamza ali mazhari",numbers=73283435672,email="hamza9262@gmail.com")
#you cannot any positional arguments after a keyword or default arguments

#situation2 -> you dont have number of one students:-
def info(name,age,email,numbers=None):
    print(f"your name is {name}")
    print(f"your age  is {age}")
    print(f"your numbers is {numbers}")
    print(f"your email is {email}")
info("harsh",23,"harsh@gmail.com",12345678)

#stack memory:-

def hello1():
    hello2()
    print("hello1")
def hello2():
    hello3()
    print("hello2")
def hello3():
    hello4()
    print("hello3")
def hello4():
    print("hello4")
hello1()
'''
#return keyword:-

# def hello():
#     print("how are you")
#     return "what is your name" #return is like break statement in function, after return keyword no lines will executes
# hello()
# a=hello()
# print(a)

# def hello():
#     print("how are you")
#     return "what is your name"
#     print("wow") #it wi
# hello()


#print number from 1 to thousands using function

# def number(a=1,n=100):
#     print(a)
#     if(a==n):
#         return 0
#     number(a+1,n)
# a=int(input("enter the initial number = "))
# b=int(input("enter the last number = "))
# number(a,b)

def number(a=1,n=100):
    if(a==n+1):
        return 0
    number(a+1,n)
    print(a)
number()