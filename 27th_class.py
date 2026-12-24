#finding mean value in a list

# l=[10,20,30,40]
# n=len(l)
# sum=0
# for i in range(n):
#     sum=sum+l[i]
# print(sum)
# print(f"mean is {sum/n}")

l=[1,2,2,3,1,4]
res=[]
for i in l:
    if i not in res:
        res.append(i)
print(res)