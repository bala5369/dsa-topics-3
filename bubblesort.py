#code to implement bubble sort
a=list(map(int,input("enter list of numbers").split()))
n=len(a)
for i in range(n):
    for j in range(0,n-i-1):
        if a[j]>a[j+1]:
            a[j],a[j+1]=a[j+1],a[j]
print("sorted array:",a)
r=" ".join(map(str,a))#for not getting output in a list we have converted it into string and mapped each value 
print("sorted array:",r)
