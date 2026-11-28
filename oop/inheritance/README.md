# Python Inheritance

## What is inheritance?

Inheritance allows a child class to acquire attributes and methods from a parent class.

It helps us reuse common functionality instead of writing the same code repeatedly.

## Important terminology

- **Parent class:** The class whose attributes and methods are inherited.
- **Child class:** The class that inherits from another class.
- **Inheritance:** The relationship between parent and child classes.

## Syntax

```python
class Parent:
    pass

class Child(Parent):
    pass
```

## Important points

1. A child class inherits accessible methods and attributes from its parent.
2. A child class can define its own methods.
3. A child class can override inherited methods.
4. One class can create multiple objects.
5. Inheritance is useful for sharing common functionality.

## LidShare example

```python
class User:
    def display_profile(self):
        print("User profile")


class Creator(User):
    def upload_lid(self):
        print("Uploading a Lid")


creator = Creator()

creator.display_profile()
creator.upload_lid()
```

## Key takeaway

Inheritance establishes a relationship between classes and promotes code reuse.

**One parent class → Multiple child classes → Multiple objects.**