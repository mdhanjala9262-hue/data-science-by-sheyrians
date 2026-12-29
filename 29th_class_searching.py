#linear search
a=[12,45,67,23,89,34,78,0]

target = int(input("please tell the number = "))

for i in range(len(a)):
    if(target==a[i]):
        print(f"you number is at the index {i}")
        break
else:
    print("element not found")