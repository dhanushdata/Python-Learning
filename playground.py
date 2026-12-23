class User:
    def __init__(self, username):
        self._username = username

    @property
    def username(self):
        print("Getter called!")
        return self._username

    @username.setter
    def username(self, new_username):
        print("Setter called!")

        if not new_username:
            print("Username cannot be empty!")
            return

        self._username = new_username


# Create an object
user = User("Dhanush")

# Read the username (getter)
print("Current username:", user.username)

# Update the username (setter)
user.username = "Alex"

# Read the updated username (getter)
print("Updated username:", user.username)

# Try an invalid update
user.username = ""

# Check the username again
print("Final username:", user.username)