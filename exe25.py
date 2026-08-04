class teacher:
    def __init__(self,Name,REG):
        self.name=Name
        self.reg=REG
    def display (self):
        print("name:",self.name)
        print("register number:",self.reg)

t1=teacher("jeeva",24)

t2=teacher("jeni",18)

t1.display()
t2.display()