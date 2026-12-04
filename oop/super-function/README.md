# Python OOP — `super()` Function

## 1. What is `super()`?

`super()` is a built-in Python function used inside a child class to access methods from the next class in the inheritance order.

In our current examples, we use `super()` to access the parent class's:

- Constructor (`__init__()`)
- Methods

It allows a child class to reuse existing parent-class functionality instead of rewriting the same code.

## 2. Why do we need `super()`?

Consider our `User` and `Creator` classes.

- `User` is the parent class.
- `Creator` is the child class.
- `Creator` inherits from `User`.

Sometimes, the child class needs to add its own functionality while keeping the functionality already defined in the parent class.

This is where `super()` becomes useful.

We will explore two situations:

1. Calling the parent constructor from the child constructor.
2. Calling the parent method from an overridden child method.

---

## 3. Using `super()` with a Constructor

### The concept

When a child class defines its own `__init__()` method, it overrides the inherited constructor.

If we still need the parent's constructor to initialize its attributes, we can call it using:

```python
super().__init__()
```

This allows the child class to reuse the parent's initialization logic.

### Example

File: `constructor_with_super.py`

```python
class User:
    def __init__(self, username, email):
        self.username = username
        self.email = email


class Creator(User):
    def __init__(self, username, email, channel_name):
        super().__init__(username, email)
        self.channel_name = channel_name


username = input("Enter username: ")
email = input("Enter email: ")
channel_name = input("Enter channel name: ")

creator1 = Creator(username, email, channel_name)

print("\nCreator Profile")
print("Username:", creator1.username)
print("Email:", creator1.email)
print("Channel:", creator1.channel_name)
```

### Logic

1. `User` defines a constructor that initializes `username` and `email`.
2. `Creator` inherits from `User`.
3. `Creator` defines its own constructor because it also needs `channel_name`.
4. `super().__init__(username, email)` calls the parent constructor.
5. The parent constructor initializes `username` and `email`.
6. `self.channel_name = channel_name` initializes the additional attribute belonging to `Creator`.

### Sample output

```text
Enter username: dhanush
Enter email: dhanush@example.com
Enter channel name: Dhanush Tech

Creator Profile
Username: dhanush
Email: dhanush@example.com
Channel: Dhanush Tech
```

### Important point

Without `super().__init__(username, email)`, the parent's constructor would not automatically run just because the child inherits from the parent.

Therefore, `username` and `email` would not be initialized by the parent constructor in this example.

---

## 4. Using `super()` with an Overridden Method

### The concept

In method overriding, a child class defines a method with the same name as a method in its parent class.

Normally, the child's implementation takes priority when called on a child object.

However, sometimes we don't want to completely replace the parent's functionality. We want to reuse it and add something extra.

We can achieve this using:

```python
super().method_name()
```

### Example

File: `parent_method_with_super.py`

```python
class User:
    def welcome(self):
        print("Welcome to LidShare!")


class Creator(User):
    def welcome(self):
        super().welcome()
        print("Welcome to Creator Studio!")


creator1 = Creator()
creator1.welcome()
```

### Logic

1. `User` defines the `welcome()` method.
2. `Creator` inherits from `User`.
3. `Creator` overrides the `welcome()` method.
4. Inside the overridden method, `super().welcome()` calls the inherited parent implementation.
5. The next `print()` statement adds the Creator-specific welcome message.

### Output

```text
Welcome to LidShare!
Welcome to Creator Studio!
```

### Important point

Here, the child class does not completely replace the parent's behavior.

Instead:

- `super().welcome()` reuses the parent method.
- The additional `print()` statement extends its functionality.

This is useful when the child needs the parent's existing behavior along with its own behavior.

---

## 5. Difference Between Inheritance, Method Overriding and `super()`

| Concept | Purpose |
|---|---|
| Inheritance | Allows a child class to reuse functionality from a parent class. |
| Method overriding | Allows a child class to provide its own implementation of an inherited method. |
| `super()` | Allows a child class to access the next implementation in the inheritance order. |

### Quick comparison

**Without `super()`:**

The child can provide its own implementation of an overridden method without calling the parent's implementation.

**With `super()`:**

The child can call the inherited implementation and then add its own functionality.

---

## 6. Important Points to Remember

1. `super()` is commonly used in inheritance.
2. `super().__init__()` calls the next constructor in the inheritance order.
3. `super().method_name()` calls the next implementation of a method.
4. A child class can use `super()` to reuse existing functionality instead of duplicating code.
5. `super()` is not limited to constructors; it can be used with other inherited methods too.
6. In our current single-inheritance examples, `super()` accesses the parent class implementation.

**Technical note:** `super()` follows Python's Method Resolution Order (MRO). In our current `User → Creator` examples, the next class in that order is `User`.

---

## 7. Files in This Folder

```text
super-function/
│
├── README.md
├── constructor_with_super.py
└── parent_method_with_super.py
```

| File | What it demonstrates |
|---|---|
| `constructor_with_super.py` | Calling the parent constructor using `super().__init__()`. |
| `parent_method_with_super.py` | Calling the parent method using `super().welcome()`. |

---

## 8. Practice and Testing

Run each program separately:

```bash
python constructor_with_super.py
```

```bash
python parent_method_with_super.py
```

Observe how the parent functionality is reused in both examples.

## 9. Quick Revision

- `super()` helps a child class access the next implementation in the inheritance order.
- `super().__init__()` reuses constructor logic.
- `super().welcome()` reuses an inherited method.
- We can combine parent functionality with additional child functionality.

**Learning sequence:**

Logic → Code → Test → Understand → Document → GitHub