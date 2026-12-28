#find the largest element in the list

l=[12,23,13,45,12,78,15]
size=len(l)
largest =l[0]
index=0
for i in range(1,size):
    if(l[i]>largest):
        index =i
        largest=l[i]
print(f"largest number is {largest} at index {index}")

#sort
a=[12,67,13,82,45,112,12]
for i in range(len(a)-1):
    for j in range(len(a)-1-i):
        if(a[j]>a[j+1]):
            a[j],a[j+1]=a[j+1],a[j]
        else:
            continue
print(a)
