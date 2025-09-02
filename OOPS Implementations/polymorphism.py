#Polymorphism

##Run Time Polymorphism

class Animal:  
    def sound(self):
        print("Some generic animal sound")

class Dog(Animal):  
    def sound(self):
        print("Woof Woof!")

class Cat(Animal):   
    def sound(self):
        print("Meow Meow!")

animals = [Dog(), Cat(), Animal()]

for animal in animals:
    print(animal.sound())  