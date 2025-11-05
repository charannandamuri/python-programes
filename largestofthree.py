a=float(input("enter first number"))
b=float(input("enter second number"))
c=float(input("enter thrid number"))
if a>=b and a>=c:
    print(a)
else:
    if b>=a and b>=c:
        print(b)
    else:
        print(c)        
print(max(a,b,c))