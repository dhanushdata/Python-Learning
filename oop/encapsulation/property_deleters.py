class User:

    def __init__(self, username):
        self._username = username

    @property
    def username(self):
        return self._username

    @username.setter
    def username(self, new_username):
        if not new_username:
            raise ValueError("Username cannot be empty!")

        self._username = new_username

    @username.deleter
    def username(self):
        print("Deleting username...")
        del self._username


# Create an object
user = User("Dhanush")

# Getter
print(user.username)

# Setter
user.username = "Alex"
print(user.username)

# Deleter
del user.username

user.username