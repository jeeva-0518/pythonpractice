class laptop:
    price=int()
    processor=""
    ram=""

hp=laptop()
dell=laptop()
lenovo=laptop()

hp.price=int(50000)
dell.price=int(6000)
lenovo.price=int(70000)

hp.processor="i5"
dell.processor="i7"
lenovo.processor="i9"

hp.ram="8gb"
dell.ram="12gb"
lenovo.ram="16gb"

print("HP")
print(hp.price)
print(hp.processor)
print(hp.ram)

print("DELL")
print(dell.price)
print(dell.processor)
print(dell.ram)

print("Lenovo")
print(lenovo.price)
print(lenovo.processor)
print(lenovo.ram)

