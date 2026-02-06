#code to serach element in a list using jumpsearch log(n)
'''we does the root of search element and then divides the list into the divisiom value sets and then search at the end it performs ths bin_search'''
#code to perform jump search on a sorted array and print the index of searched element
'''elements must be only sorted or sort initially before search'''
import math
def jsearch(arr,key):
    n=len(arr)
    if n==0:
        return -1
    step=int(math.sqrt(n))#round
    while arr[min(step,n)-1]<key:
        prev=step
        step+=int(math.sqrt(n))
        if prev>=n:
            return -1
    while arr[prev]<key:
        prev+=1
        if prev==min(step,n):
            return -1
    if arr[prev]==key:
        return prev
    return -1

arr=list(map(int,input("enter elements with spaces:").split()))
arr.sort()
key=int(input("enter element to be searched:"))
result=jsearch(arr,key)
if result!=-1:
    print(f"Target {key} found at index:{result}")
else:
    print("element not found")