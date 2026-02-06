#find the highest last digit in a list of integers with custom logic 
n=list(map(int,input("enter list of numbers:").split()))
r=max(n,key=lambda x: x%10)
print(r)