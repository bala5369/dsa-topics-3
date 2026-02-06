#code to pull highest occurences element in a array data structure and return the element
arr=list(map(int,input("enter list of elements:").split()))
c=0
freq={}
for i in arr:
    freq[i]=freq.get(i,0)+1
max_element=max(freq,key=lambda x: freq[x])
print(max_element )