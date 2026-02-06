#code to sort element using pancake sorting technique
def flip(arr,k):
    start=0
    while start<k:
        arr[start],arr[k]=arr[k],arr[start]
        start+=1
        k-=1
def pcsort(arr):
    n=len(arr)
    for curr_size in range(n,1,-1):
        max_index=arr.index(max(arr[:curr_size]))
        if max_index!=curr_size:
            flip(arr,max_index)
            flip(arr,curr_size-1)
arr=list(map(int,input().split()))
pcsort(arr)
print(arr)
