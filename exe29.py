class dad():
    def money(self):
        print("dad has 1 crore")

class land():
    def land(self):
        print("dad has 2 acres of land")

class son1(dad,land):
    pass
class son2(dad,land):
    pass
class son3(dad,land):
    pass

s1=son1()
s1.money()
s1.land()
s2=son2()
s2.land()
s2.money()
s3=son3()
s3.money()
s3.land()