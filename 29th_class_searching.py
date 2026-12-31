#linear search
# a=[12,45,67,23,89,34,78,0]
# 20
# target = 89

# for i in range(len(a)):
#     if(target==a[i]):
#         print(f"you number is at the index {i}")
#         break
# else:
#     print("element not found")


#binary search algorithm
'''a=[12,16,30,38,49,68,70]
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
else:
    print(f"element doesnt found")
'''
# def binary_binarysearch(a,target):
#     start=0
#     stop=len(a)-1
#     attempt=0
#     while(start<=stop):
#         attempt +=1
#         mid=(start+stop)//2
#         if(target==a[mid]):
#             return "your number found at index  attempt"
            
#         elif(target<a[mid]):
#             stop=(mid-1)
#         elif(target>a[mid]):
#             start=mid+1
#     else:
#         return (f"element doesnt found")
# binary_binarysearch([12,16,30,38,49,68,70],30)

'''"""
# Mean of List Elements
#
# Calculate the average of all elements in a list.
#
# Example:
# Input: [10, 20, 30, 40]
# Output: Mean = 25.0
"""

# list = [10, 20, 30, 40]
# n = len(list)
# sum =0
# for elem in list:
#     sum+=elem
# print(f"mean is {sum/n}")


"""
Write a Python program to remove duplicate elements from a list while keeping their original order.

Input: [1, 2, 2, 3, 1, 4]
Output: [1, 2, 3, 4]
Condition: Don't use set().

"""
# nums = [1, 2, 2, 3, 1, 4]
# result = []
# for n in nums:
#     if n not in result:
#         result.append(n)
# print(result)

"""
# Print Positive and Negative Elements of a List
#
# Print positive and negative elements separately.
# Ignore zero.
#
# Example:
# Input: [10, -5, 20, -3, 0, 8][10, -5, 20, -3, 0, 8]
# Output:
# Positive: 10 20 8
# Negative: -5 -3

"""

# arr = [10,-5,20,-3,0,8]


# print("positive")
# for elem in arr:
#     if elem>0:
#         print(elem)
        
# print("negative")
# for elem in arr:
#     if elem <0:
#         print(elem)
        
"""
# Find the Greatest Element
#
# Find the greatest element 
#
# Example:
# Input: [2, 96, 69, 77, 145, 20]
# Output: Max element = 145 
# found at 4 index
"""

# arr =[2, 96, 69, 77, 145, 20]
# max = arr[0]
# index =0
# for i in range(1,len(arr)):
#     elem = arr[i]
#     if elem > max:
#         max = elem
#         index = i
    
# print(f"max is {max} at index {index}")

"""
Question: Sort a List in Ascending Order

Write a Python program to sort the elements of a list in
ascending order without using the built-in sort() method.

Example:
Input:  [64, 34, 25, 12, 22, 11, 9]
Output: [9, 11, 12, 22, 25, 34, 64]
"""
# arr = [64, 34, 25, 12, 22, 11, 9]
# n = len(arr)

# for i in range(n):
#     for j in range(n-i-1):    
#         if arr[j] > arr[j+1]:
#             arr[j] , arr[j+1] = arr[j+1] , arr[j]

# print(arr)

"""
Question: Rotate a List to the Right by K Positions

Write a Python program to rotate a list to the right by K positions
using a loop.

Example:
Input:
arr = [1, 2, 3, 4, 5]
k = 4

Output:
[4, 5, 1, 2, 3]
# """

# arr = [1, 2, 3, 4, 5]
# k = 2

# for i in range(k):
#     last= arr.pop()
#     arr.insert(0,last)
# print(arr)
    
"""
# Find the Second Greatest Element
#
# Find the second-greatest distinct element.
#
# Example:
# Input: [2, 96, 69, 77, 145, 20]
# Output: Second greatest element = 96
"""

# numbers = [2, 96, 69, 77, 145, 20]
# lar = numbers[0]

# for num in numbers:
#     if num>lar:
#         lar=num
# numbers.remove(lar)

# sec = number[0]
# for num in numbers:
#     if num>sec:
#         sec=num
# print(f"second largest:",{sec})

"""
Question: Merge Two Sorted Lists Without Using sort()

Write a Python program to merge two sorted lists into a single
sorted list without using the sort() function or any Sorting Algo.

Example:
Input:
arr1 = [1, 4, 7, 10]
arr2 = [2, 3, 8, 9]

Output:
[1, 2, 3, 4, 7, 8, 9, 10]
"""

# arr1 = [1, 4, 7, 10]
# arr2 = [2, 3, 8, 9]

# result = arr1 + arr2   

# for i in range(len(result)):
#     for j in range(len(result) - 1):
#         if result[j] > result[j + 1]:
#             result[j], result[j + 1] = result[j + 1], result[j] 

# print(result)

"""
# Palindromic List
#
# Check whether the list reads
# the same from front and back.
#
# Example:
# Input: [2, 3, 15, 15, 3, 2]
# Output: Palindromic List
"""

"""
# Find the Pair with the Given Sum
#
# Find all pairs of elements whose sum equals a given target.
#
# Example:
# Input: [2, 4, 3, 5, 7, 8]
# Target: 10
#
# Output:
# (2, 8)
# (3, 7)
"""
'''
n=[2, 4, 3, 5, 7, 8]
target=10

for i in range(len(n)):
    number=[]
    for j in range(i+1,len(n)):
        if(n[i]+n[j]==target):
            number.append([n[i],n[j]])
            print(number)
        
