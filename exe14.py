c=int(input("enter your range:"))
a=[]
print("enter the numbers")
for i in range (c):
    b=int(input("enter the number "+str(i+1)+":"))
    a.append(b)
print(a)

sum=0
for i in  a:
    sum=sum+i
print(sum)