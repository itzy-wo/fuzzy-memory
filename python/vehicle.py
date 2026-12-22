class vehicle:
    #declaring a parameterised constructor
    def __init__(self,**kwargs):
        self.brand=kwargs.get('brand')
        self.model=kwargs.get('model')
        self.year=kwargs.get('year')
    def display_info(self):
        print(f"Vehicle details :\nBrand :{self.brand}\nmodel :{self.model}\nYear :{self.year}")
        