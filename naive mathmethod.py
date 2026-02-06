#array approaches
'''bruteforce
   one pass
   naives math approach
   dict approach-hash
   auxillary space approach
   in-place modification approach'''
#code to find the missing numbers from 1 to n using nives math approach
arr=list(map(int,input("enter nums:").split()))
n=len(arr)+1
der_sum=n*(n+1)//2
val_sum=sum(arr)
print("missing numbers is:",der_sum-val_sum)