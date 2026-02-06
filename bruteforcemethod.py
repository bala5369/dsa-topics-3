#code to remove the duplicate elements in a list while preserving the order of elements
arr=list(map(int,input("enter nums:").split()))
unique=[]
for i in arr:
    if i not in unique:
        unique.append(i)
print("list after removing duplicates :",unique)