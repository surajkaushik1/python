class Animal:
    def __init__(self,name):
        self.name=name

    def eat(self):
        print(f"{self.name} is eating")

class dog(Animal):
    def bark(self):
        print(f"{self.name} is barking")

class cat(Animal):
    def meow(self):
        print(f"{self.name} is meowing ")

d = dog("dog")
c = cat("cat")

c.eat();
c.meow();
d.eat();
d.bark();
