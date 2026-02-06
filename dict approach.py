'''code to count the repeated value in a list and print it as dictionary where value will be key and count will be value.'''
#code to count recurring frequency of numbers in an array using dict approach/hashing technique
arr=list(map(int,input("enter list of numbers:").split()))
freq={}
for num in arr:
    freq[num]=freq.get(num,0)+1
for k,v in freq.items():
    print(k,"->",v)
