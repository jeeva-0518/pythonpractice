class lap:
    chargertype="C-type"

    def __init__ (self):
        self.brand=""
        self.price=18000

    def setprice(self,price):
        self.price=price

    def getprice(self):
        print("price:",self.price)

    @classmethod
    def changechargetype(cls):
        cls.chargertype="B-type"
        print("charger type changed to B")

    @staticmethod
    def info():
        print("this is laptop class")

hp=lap()
hp.setprice(20000)
hp.getprice()

lap.changechargetype()
hp.info()
