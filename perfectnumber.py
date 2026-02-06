'''#code to check perfect number
n=1000
fact=[]
s=0
#while i<1000:
for i in range(1,1000):
    if n%i==0:
        fact.append(i)
    for a in fact:
       s+=a
if s==n:
   print(n,"is a perfect number")
else:
   print(n,"is not a perfect number")'''
#code to print all the perfect numbers from 1 to 1000
n=1001
fact=[]
s=0
for i in range(1,n):
   if n%i==0:
        fact.append(i)
print(fact)
for a in fact:
       s+=a
print(s)
if s==1000:
   print(n,"is a perfect number")
else:
   print(n,"is not a perfect number")
   


