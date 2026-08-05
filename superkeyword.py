class a():
    def __init__(self):
        print("This is class A")

class b(a):
    def __init__(self):
        super().__init__()
        print("This is class B")

class c(b):
    def __init__(self):
        super().__init__()
        print("This is class C")

obj=c()