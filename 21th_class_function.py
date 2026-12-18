#functions:-

#user defined function:-
# def hello():
#     print("hello how are you doing")
# hello()

a=121
b=456
c=587
def pelindrome(a:int): # 'a' is the parameter 
    copy=a
    rev=0
    while(a>0):
        b=a%10
        rev=rev*10+b
        a=a//10
    if(copy==rev):
        print("it is pelindrome")
    else:
        print("it is not a pelindrome")
pelindrome(121) 
pelindrome(456)
pelindrome(587)
pelindrome(131)

