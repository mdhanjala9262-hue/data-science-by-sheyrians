# print(dir(list))
# help(list)

#append
a=[10,20,30,40]
a.append(50) 
print(a)
a.append("hello")
print(a)

#copy
a=[10,20,30,40]
b=a.copy()
print(b)

#count
a=[10,20,30,40,10]
b=a.count(10)
print(b)

#extend
a=[10,20,30,40]
a.extend([1,2,3,4])
a.extend("hello")
print(a)