#control flow statement, loops:-

#types of loops
# 1, for loop
# 2,while loop

# for loop:-
#range(starts,stop,step)

# a=range(0,10,2)
# print(a)

# for i in range(1,1001):
#     print("haaaaaaaa")

# for i in range(20,71):
#     print(i)
# for i in range(-20,21):
#     print(i)
# for i in range(80,-51,-1):
#     print(i)


#1st method
# for i in range(5,51,5):
#     print(i)
# # 2nd method
# for i in range(1,11):
#     print(5*i)

a= int(input("enter the number you want"))
for i in range(a,(a*10)+1,a):
    print(i)