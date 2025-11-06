class bike:
    def __init__(self,name,model,year):
        self.name = name
        self.model = model
        self.year = year
    
    def start(self):
        print(f"{self.name}  {self.model}  {self.year}")
    def stop(self):
        print(f"{self.name}  {self.model}  {self.year}")

bike1 = bike("ROYAL ENFEILD","GT 650","2020");
bike2 = bike("KAVASKHI","H2R","2020");

bike1.start();
bike2.stop();

