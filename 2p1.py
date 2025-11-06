class car:
    def __init__(self,name,model,year):
        self.name= name
        self.model=model
        self.year= year
    
    def start(self):
        print(f'{self.name},{self.model}and{self.year}')

    def stop(self):
        print(f'{self.name},{self.model}and{self.year}')

car1=car("bmw","m4","2017");
car2=car("bmw","m4","2019");

car1.start();
car2.stop();