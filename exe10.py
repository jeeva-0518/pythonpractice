sub1=int(input("sub1 mark:"))
sub2=int(input("sub2 mark:"))
sub3=int(input("sub3 mark:"))
sub4=int(input("sub4 mark:"))
sub5=int(input("sub5 mark:"))
a=int(sub1+sub2+sub3+sub4+sub5)
b=int(a/5)
print("average:",b)
if(b<=35):
    print("aditional class is required")
else:
    print("you are good to go")