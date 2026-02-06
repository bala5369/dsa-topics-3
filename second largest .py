#code to print second largest  without any functio or logic
n=list(map(int,input().split()))
l=max(n,key=abs)
n.remove(l)
sl=max(n,key=abs)
print(sl)