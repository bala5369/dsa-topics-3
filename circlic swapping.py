#code to rotate or swap 3 numbers
a,b,c=map(int,input("enter 3 numbers:").split())
a=a+b+c
b=a-(b+c)
c=a-(b+c)
a=a-(b+c)
print(f"a,b,c after swapping are:{a,b,c} ")