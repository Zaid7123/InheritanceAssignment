
class Swimmer:
    def swim(self):
        print("Swimming in water.")

class Walker:
    def walk(self):
        print("Walking on land.")

class Amphibian(Swimmer, Walker):
    pass

#Example usage
a = Amphibian()
a.swim()
a.walk()
