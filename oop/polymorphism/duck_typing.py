class Dog:
    def speak(self):
        print("Dog barks")


class Person:
    def speak(self):
        print("Person speaks")


class Robot:
    def speak(self):
        print("Robot speaks")


# A reusable function
def make_sound(obj):
    obj.speak()


# Different objects, same expected behavior
speakers = [Dog(), Person(), Robot()]

for speaker in speakers:
    make_sound(speaker)