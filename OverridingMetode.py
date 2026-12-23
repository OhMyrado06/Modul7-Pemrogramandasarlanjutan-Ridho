class Vehicle:
    def start_engine(self):
        print("Mesin kendaraan dinyalakan")

class Car(Vehicle):
    def start_engine(self):
        super().start_engine()  # Memanggil metode dari superclass
        print("AC mobil dinyalakan")

# Objek dari kelas Car
car = Car()
car.start_engine()
