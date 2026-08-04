class dad():
    def phone(self):
        print("dad has iphone 14")

class mom(dad):
    def iphone(self):
        print("mom has iphone 15")

class son(mom):
    def applephone(self):
        print("son has iphone 13")

ram=son()
ram.phone()
ram.iphone()
ram.applephone()
