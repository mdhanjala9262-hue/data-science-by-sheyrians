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

#index 
a=[10,20,30,40,10]
print(a.index(10))

#insert
a=[10,20,30,40,60]
a.insert(4,50)
print(a)

#remove
a=[10,20,30,40]
print(a.pop(2))
print(a)

#remove
a=[10,20,30,400]
a.remove(400)
print(a)

#sort
a=[10,400,300,40]
a.sort()
print(a)
a.sort(reverse=True)
print(a)
