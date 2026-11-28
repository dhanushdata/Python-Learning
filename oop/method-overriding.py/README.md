# Python OOP — Method Overriding

## 1. What is Method Overriding?

Method overriding happens when a child class provides its own implementation of a method that already exists in its parent class.

The child implementation takes priority when that method is called on a child object.

## 2. Basic example

```python
class User:
    def welcome(self):
        print("Welcome to LidShare!")


class Creator(User):
    def welcome(self):
        print("Welcome to LidShare Creator Studio!")


user1 = User()
creator1 = Creator()

user1.welcome()
creator1.welcome()
```

### Output

```text
Welcome to LidShare!
Welcome to LidShare Creator Studio!
```

### Explanation

- `User` defines the `welcome()` method.
- `Creator` inherits from `User`.
- `Creator` provides its own `welcome()` implementation.
- Python uses the child's implementation when called on a `Creator` object.

## 3. Method Overriding with Instance Attributes

```python
class User:
    def __init__(self, username):
        self.username = username

    def welcome(self):
        print(f"Welcome to LidShare, {self.username}!")


class Creator(User):
    def welcome(self):
        print(f"Welcome to Creator Studio, {self.username}!")


username = input("Enter username: ")

creator1 = Creator(username)
creator1.welcome()
```

### Explanation

- `Creator` inherits the parent's constructor.
- The parent constructor initializes `self.username`.
- `Creator` overrides the parent's `welcome()` method.
- The overridden method can still access inherited instance attributes.

## 4. Important points to remember

1. Method overriding requires inheritance.
2. The child class defines a method with the same name as the parent's method.
3. The child's implementation takes priority for child objects.
4. The parent method is not deleted.
5. `super()` can be used when the child wants to extend the parent's method instead of completely replacing its behavior.

## 5. Quick revision

- Parent method: Original implementation.
- Child method: New implementation.
- Method overriding: Child provides its own implementation of an inherited method.

## 6. Practical examples

See:
- `basic_overriding.py`
- `overriding_with_attributes.py`

Learning sequence:

**Logic → Code → Test → Understand → Document → GitHub**