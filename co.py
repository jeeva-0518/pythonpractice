class goa:
    name=""
    drink=" "
    def party(self):
        print("lets party")
    def beach(self):
        print("enjoying the beach")

a1=goa()
a2=goa()

a1.name="Jeeva"
a2.name="Jeni"


a1.drink="yes"
a2.drink="no"


print(a1.name)
print("can you drink:",a1.drink)

print(a2.name)
print("can you drink:",a2.drink)


a1.party()
a2.beach()
    