a=int(input("enter the number:"))
b=int(input("enter the number:"))
operator=input("add/div/sub/mul:")
if(operator=="add"):
    print(a+b)
elif(operator=="sub"):
    print(a-b)
elif(operator=="mul"):
    print(a*b)
elif(operator=="div"):
    print(a/b)
else:
    print("invalid input")