class cat:
    def sound(self):
        print("mewo")
class dog:
    def sound(self):
        print("bark")
class cow:
    def sound(self):
        print("ummhaa")
def make_sound(animal):
    animal.sound()
c=cat()
d=dog()
co=cow()
make_sound(c)
make_sound(d)
make_sound(co)

    
    
