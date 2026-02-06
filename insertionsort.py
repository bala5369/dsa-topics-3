#code to implement insertion sort
n=list(map(int,input("enter a list of elements:").split()))
l=len(n)
for i in range(1,l):
    k=n[i]
    j=i-1
    while j>=0 and k <n[j]:
        n[j+1]=n[j]
        j-=1
    n[j+1]=k
print(n)