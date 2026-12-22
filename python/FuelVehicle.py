from vehicle import vehicle
class FuelVehicle(vehicle):
    #declaration of constructor
    def __init__(self,**kwargs):
        self.fuel_type=kwargs.get('fuel_type')
        self.mileage=kwargs.get('mileage')
        super().__init__(**kwargs)
    def fuel_details(self):
        print(f"Fuel Details \n Fuel type : {self.fuel_type} \n Mileage :{self.mileage}")
        
    