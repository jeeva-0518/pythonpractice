class person():
    def __init__(self,name,age):
        print("This is person class")
        self.name=name
        self.age=age

class student(person):
    def __init__(self,rollno,name,age):
        super().__init__(name,age)
        self.rollno=rollno

    def display(self):
        print("Name:",self.name)
        print("Age:",self.age)
        print("Roll No:",self.rollno)

s1=student("jeeva",101,"A")
s1.display()