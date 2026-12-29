# polymorphism example one operator with different work known as operator overloading
print(1+2, "hello"+"world")

#method overriding
class Animal:
    def sound(self):
        print("Animal makes a sound")

class Dog(Animal):
    def sound(self):
        print("Dog barks")

dog = Dog()
dog.sound()  

# Duck typing
class Bird:
    def fly(self):
        print("Bird is flying")

class Airplane:
    def fly(self):
        print("Airplane is flying")

def make_it_fly(flying_object):
    flying_object.fly()

bird = Bird()
airplane = Airplane()

make_it_fly(bird)      
make_it_fly(airplane)  