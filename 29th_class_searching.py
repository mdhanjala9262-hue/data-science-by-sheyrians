#linear search
# a=[12,45,67,23,89,34,78,0]

# target = int(input("please tell the number = "))

# for i in range(len(a)):
#     if(target==a[i]):
#         print(f"you number is at the index {i}")
#         break
# else:
#     print("element not found")


#binary search algorithm

a=[12,16,20,38,49,68,70]
target= int(input("enter the target number = "))
start=0
stop=len(a)-1
attempt=0
while(start<=stop):
    attempt +=1
    mid=(start+stop)//2
    if(target==a[mid]):
        print(f"your number found at index {mid} in {attempt} attempt")
        break
    elif(target<a[mid]):
        stop=(mid-1)
    elif(target>a[mid]):
        start=mid+1
