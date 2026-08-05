try:
    a=int(input("Enter a number: "))
    b=int(input("Enter a number: "))
    c=a/b
    print(c)

except Exception as e:
    print("something went wrong")

finally:
    print("This is finally block")