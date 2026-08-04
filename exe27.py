class phone:
    chargetype="c-type"
    def __init__(self,brand,price):
        self.brand=brand
        self.price=price
    def display(self):
        print("Brand:",self.brand)
        print("Price:",self.price)
        print("chargetype:",self.chargetype)

phone.chargetype="B-type"

realme=phone("Realme","10000")
realme.display()

print()

vivo=phone("Vivo","12000")
vivo.display()
