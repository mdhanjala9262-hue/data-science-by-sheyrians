# # print(dir(list))
# # help(list)

# #append
# a=[10,20,30,40]
# a.append(50) 
# print(a)
# a.append("hello")
# print(a)

# #copy
# a=[10,20,30,40]
# b=a.copy()
# print(b)

# #count
# a=[10,20,30,40,10]
# b=a.count(10)
# print(b)

# #extend
# a=[10,20,30,40]
# a.extend([1,2,3,4])
# a.extend("hello")
# print(a)

# #index 
# a=[10,20,30,40,10]
# print(a.index(10))

#insert
# a=[10,20,30,40,60]
# a.insert(4,50)
# print(a)

# #remove
# a=[10,20,30,40]
# print(a.pop(2))
# print(a)

# #remove
# a=[10,20,30,400]
# a.remove(400)
# print(a)

# #sort
# a=[10,400,300,40]
# a.sort()
# print(a)
# a.sort(reverse=True)
# print(a)

# #first approach of solving pelindromic question question1
# a=[2,3,5,3,2]
# s=(len(a)-1)
# b=[]
# j=0
# for i in range(s,-1,-1):
#    b.append(a[i])
#    j +=1
# if(a==b):
#    print("it is pelindrome")
# else:
#    print("it is not pelindrome")

a=[2,3,4,8,4,3,2]

s=len(a)
j=len(a)-1
for i in range(0,s//2+1):
   if(a[j]!=a[i]):
      break
   j -=1
else:
   print("pelindrome")
