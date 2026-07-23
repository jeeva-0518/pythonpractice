salary=int(input("enter your salary:"))
age=int(input("enter your age:"))
if((salary>=20000 or age<=25)):
    loanamount=int(input("enter your loan amount:"))
    if(loanamount<=50000):
        print("eligible for loan")
    else:
      print("maximum loan amount is 50000")

else:
    print("not eligible for loan")
