#find the largest element in the list

l=[12,23,13,45,12,78,15]
size=len(l)
largest =l[0]
for i in range(1,size):
    if(l[i]>largest):
        largest=l[i]
print(f"largest number is {largest}")

