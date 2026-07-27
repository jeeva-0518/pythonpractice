s_username="Jeeva"
s_password=int("123")
a=input("enter your username:")
b=int(input("enter your password:"))
def validate():
    if(a==s_username and b==s_password):
        return"True"
    else:
        return "False"
print(validate())