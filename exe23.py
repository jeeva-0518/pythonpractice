class student:
    def __init__(self):
        self.name="jeeva"
        self.regno="1234"
    def display(self):
        print("name:",self.name)
        print("register number:",self.regno)
s1=student()
s2=student()

s1.name="nandha"
s1.regno="12"

s2.name="manoj"
s2.name="23"

s1.display()
s2.display()