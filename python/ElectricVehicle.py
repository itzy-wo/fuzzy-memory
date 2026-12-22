from vehicle import vehicle
class ElectricVehicle(vehicle):
    #declaring 
    def __init__(self,**kwargs):
        self.battery_capacity=kwargs.get('battery_capacity')
        self.driving_range=kwargs.get('driving_range')
        super().__init__(**kwargs)
    def battery_details(self):
        super().display_info()
        print(f"Electric details \n Battery capacity :{self.battery_capacity} \n Driving range : {self.driving_range}")