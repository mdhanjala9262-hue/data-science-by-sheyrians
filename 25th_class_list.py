#list:-
#syntax of list

l=[12,13,14,15,26,37,40]
print(type(l))
print(l)

#superpowers of list:-

#1)heterogenous nature ->
# - a list can store any kind of data type at the same time
a=[12,34.2,"hello",[1,2,3],True,(1,2,3)]
print(a)

#2)orderd ->
a=[10,20,30,40,50]
print (a[0])
print(a[0:3])

#3)mutable ->
# - you can change any value of list
a=[10,20,3,40]
a[2]=30
print(a)

#4)duplicate ->
# -list can store duplicate value
a=[12,12,12,12,12,12,12,12,13,14,13]
print(a)

#method 1 -> traversing over elements
a=[1,34,5,43]
for i in a:
    print(i)

#method2 -> iterating over index
a=[1,34,5,43,23]
s=len(a)
print(s)
for i in range(s):
    if(i==2):
        a[i]=30
print(a)