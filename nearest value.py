#code to find nearest value of given element
v=list(map(int,input().split()))
t=float(input())
n=v[0]
for i in v:
    if abs(i-t)<abs(n-t):
        n=i
print(n)