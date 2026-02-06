#code to find the minimum string length of userdefined array string
w=input("enter a list of words with spaces:").split()
r=min(w,key=len)#min
print("the sorted word is:",r)


