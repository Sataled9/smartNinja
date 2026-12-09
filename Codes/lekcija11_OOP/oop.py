# OOP
# Model je načrt
class Avto:
    def __init__(self, znamka, model, barva, motor):
        self.znamka = znamka
        self.model = model 
        self.barva = barva
        self.motor = motor
        self.hitrost = 0 #ni zgoraj navedeno hitrost ker je nula

    # Function / metoda
    def pospesi(self):
        self.hitrost += 10 

    def zaviraj(self):
        self.hitrost -= 10

# Objeects
avto1 = Avto("BNW", "M3", "Črna", "Bencin")
avto2 = Avto("Mazda", "cx", "radeča", "bencin")

avto1.pospesi()
avto1.pospesi()
avto1.zaviraj()
avto1.zaviraj()


print(avto1.hitrost)

