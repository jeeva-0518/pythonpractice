class Laptop:
    def __init__(self, price, processor, ram):
        self.price = price
        self.processor = processor
        self.ram = ram

    def display_info(self):
        print(f"Price: {self.price}")
        print(f"Processor: {self.processor}")
        print(f"RAM: {self.ram}")

# Create laptop objects using the constructor
hp = Laptop(50000, "i5", "8gb")
dell = Laptop(60000, "i7", "12gb")
lenovo = Laptop(70000, "i9", "16gb")

# Store laptops in a list
laptops = {
    "HP": hp,
    "DELL": dell,
    "Lenovo": lenovo
}



# Iterate and display information
for brand, laptop_obj in laptops.items():
    print(f"\n{brand.upper()}")
    laptop_obj.display_info()