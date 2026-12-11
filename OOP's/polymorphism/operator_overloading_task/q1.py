"""
create a distance class with a variable meters and overload + operator to add the distance of two objects
"""
class distance:
    def __init__(self,meters):
        self.meters=meters
    def __add__(self, other):
        return self.meters + other.meters
d=distance(200)
d1=distance(800)
print(d +d1)