#code to move all the zero's to the end of the array using a list with extra space (auxillary array approach)
arr=list(map(int,input("enter list of elements:").split()))
res=[]
zero=0
for num in arr:
    if num!=0:
        res.append(num)
    else:
        zero+=1
res.extend([0]*zero)
print("priotized list:",res)