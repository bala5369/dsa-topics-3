#code to perform binary search ina sorted array and print the index value of searched element O(n)/2
'''elements must be only sorted or sort initially before search'''
def binary_search(arr,key):
    low=0
    high=len(arr)-1
    while low<=high:
        mid=(low+high)//2
        if arr[mid]==key:
            return mid
        elif key<arr[mid]:
            high=mid-1
        else:
            low=mid+1
    return -1

arr=list(map(int,input("enter sorted elements with spaces:").split()))
key=int(input("enter element to be searched:"))
result=binary_search(arr,key)
if result!=-1:
    print("element found at index ",result)
else:
    print("element not found😒")
