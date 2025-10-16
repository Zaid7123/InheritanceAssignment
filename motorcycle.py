class Vehicle:
    def __init__(self, make, model):
        self.make = make
        self.model = model

class Motorcycle(Vehicle):
    def __init__(self, make, model, has_sidecar=False):
        super().__init__(make, model)
        self.has_sidecar = has_sidecar

# Zaid ka motorcycle object
zaid = Motorcycle("Honda", "125", has_sidecar=False)

print(f"Zaid's Motorcycle - Make: {zaid.make}, Model: {zaid.model}, Has Sidecar: {zaid.has_sidecar}")
