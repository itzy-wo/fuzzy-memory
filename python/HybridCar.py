from ElectricVehicle import ElectricVehicle
from FuelVehicle import FuelVehicle

class HybridCar(ElectricVehicle,FuelVehicle):
    def __init__(self,**kwargs):
        self.hybrid_mode=kwargs.get('hybrid_mode')
        super().__init__(**kwargs)
    def hybrid(self):
        print(f"Hybrid car details \n Hybrid mode : {self.hybrid_mode}")
    def display_all(self):
        self.hybrid()
        super().fuel_details()
        super().battery_details()
hc=HybridCar(brand="Toyota",
model="camry",
year=2025,
fuel_type="petrol",
mileage=20,
battery_capacity=1.6,
driving_range=2,
hybrid_mode="Automatic"
)
print(HybridCar.mro())
hc.display_all()
