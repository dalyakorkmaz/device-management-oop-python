class Device():

    def __init__(self, brand):
        self.brand = brand
    def getInformation(self):
        print("The device brand: {}".format(self.brand))

class Computer(Device):

    def __init__(self, brand, cpu):
        super().__init__(brand)
        self.cpu = cpu
    def getInformation(self):
        print("The computer brand: {}\n cpu: {}".format(self.brand, self.cpu))
    def change_brand(self, new_brand):
        self.brand = new_brand

class Laptop(Computer):

    def __init__(self, brand, cpu, weight):
        super().__init__(brand, cpu)
        self.weight = weight
    def getInformation(self):
        print("The laptop brand: {}\n cpu: {}\n weight: {}".format(self.brand, self.cpu, self.weight))
    def increase_weight(self, value):
        self.weight += value

class GamingLaptop(Laptop):
    
    def __init__(self, brand, cpu, weight, gpu):
        super().__init__(brand, cpu, weight)
        self.gpu = gpu
    def getInformation(self):
        print("The gaminglaptop brand: {}\n cpu: {}\n weight: {}\n gpu: {}".format(self.brand, self.cpu, self.weight, self.gpu))

gaminglaptop1 = GamingLaptop("Tuf", "Ryzen", 5, "NVIDIA")
gaminglaptop2 = GamingLaptop("Acer", "Amd", 6, "NVIDIA")
gaminglaptop3 = GamingLaptop("Lenovo", "Intel", 7, "Intel")

gaminglaptop1.getInformation()
gaminglaptop2.getInformation()
gaminglaptop3.getInformation()
    
        