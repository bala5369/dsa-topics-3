#sort usinfg lambda function
'''s=[("Rahul",85),("Anjali",92),("Vikram",45),("Sneha",88)]
sort_by_name=sorted(s,key=lambda x:x[0])
sort_by_marks_desc=sorted(s,key=lambda x:x[1],reverse=True)
print(sort_by_name)
print(sort_by_marks_desc)
language=["python","java","c++","javascript","ruby","c","go"]
sort_by_length=sorted(language,key=len)#sorted based on length
language.sort(key=len)
print(language)
sortedlength=sorted(language)#sorted based on alphabets
print(sortedlength)'''

#lambda arguments:expression
'''examples:lambda x:x+10
            lambda a,b:a*b
            lambda s:s.upper()
            lambda x:"even" if x%2==0 else "odd"'''
'''add=lambda x:x+10
print(add(100))
mul=lambda a,b:a*b
print(mul(5,6))
s=lambda s:s.upper()
print(s("hello world"))
eo=lambda x:"even" if x%2==0 else "odd"
print(eo(12))'''