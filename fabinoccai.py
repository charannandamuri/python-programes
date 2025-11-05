x=[]
a=0
for i in range(10):
    for j in range(i+1):
        a=int(a+j)
    x.append(a)    
print(x)