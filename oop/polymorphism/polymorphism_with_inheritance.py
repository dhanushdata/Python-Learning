class Animal:
    def speak(self):
        print("Animal makes a sound")


class Dog(Animal):
    def speak(self):
        print("Dog barks")


class Cat(Animal):
    def speak(self):
        print("Cat meows")


class Cow(Animal):
    def speak(self):
        super().speak()
        print("Cow moos")


# Create objects
dog = Dog()
cat = Cat()
cow = Cow()

# Polymorphism
animals = [dog, cat, cow]

for animal in animals:
    animal.speak()