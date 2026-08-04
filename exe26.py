class calci:
    def __init__(self,a,b):
        self.num1=a
        self.num2=b
    def add(self):
        print("add:",self.num1+self.num2)

    def sub(self):
        print("sub:",self.num1-self.num2)

    def multi(self):
        print("Multi:",self.num1*self.num2)

    def div(self):
        print("div:",self.num1/self.num2)

a1=calci(10,2)
a1.add()
a1.sub()
a1.multi()
a1.div()

