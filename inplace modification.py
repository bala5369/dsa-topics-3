#code to perform rotation ina an array left by 1 step using in place modification
'''arr=list(map(int,input("enter a list of elements:").split()))
first=arr[0]
for i in range(len(arr)-1):
    arr[i]=arr[i+1]
arr[-1]=first
print("rotated array is:",arr)'''

'''arr=list(map(int,input("enter a list of elements:").split()))
last=arr[-1]
for i in range(len(arr)-1,0,-1):
    arr[i]=arr[i-1]
arr[0]=last
print("rotated array is:",arr)'''