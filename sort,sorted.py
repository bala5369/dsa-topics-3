#builtin sort ,sorted()
'''arr=list(map(int,input("enter elements:").split()))
res=sorted(arr)'''

#builtin sort()
'''words=input("enter words:").split()
words.sort(reverse=True)
print(words)'''

#sort charactersnin a string
'''s=input("enter a string:")
sorted_char=sorted(s)
print("".join(sorted_char))'''


#sorting string without any inbuilt functions
'''s=input("enter a string:")
arr=list(s)
l=len(arr)
for i in range(0,l-1):
    for j in range(0,l-i-1):
        if arr[j]>arr[j+1]:
            arr[j],arr[j+1]=arr[j+1],arr[j]
print("".join(arr))'''

#sorting strings based on length
'''words=input("enter language:").split()
words.sort(key=len,reverse=True)
print(words)'''

