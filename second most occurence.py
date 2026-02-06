#code to print second most occurenced element in an array
arr=list(map(int,input("enter list of elements:").split()))
freq={}
for i in arr:
    freq[i]=freq.get(i,0)+1
first= second= None
for k in freq:
    if (first is None or (freq[k]>freq[first])):
        second=first
        first=k
    elif (second is None or(freq[k]>freq[second])):
        second=k
print(second)