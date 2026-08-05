f=open(r"C:\Users\Admin\Downloads\fruits\fruits.txt","a")
#content=f.read()
#print(content)

f.write("Orange\n")
f.write("Mango\n")
f.write("hi\n")
f.write("hey\n")
f.close()

f=open(r"C:\Users\Admin\Downloads\fruits\fruits.txt","r")
content=f.read()
print(content)
