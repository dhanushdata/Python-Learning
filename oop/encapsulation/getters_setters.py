class User:

    def __init__(self, username):
        self._username = username

    # Getter
    def get_username(self):
        return self._username

    # Setter
    def set_username(self, new_username):
        if not new_username:
            print("Username cannot be empty!")
            return

        self._username = new_username


# Get user input
username = input("Enter your username: ")

# Create object
user1 = User(username)

# Display current username
print("\n--- User Profile ---")
print(f"Username: {user1.get_username()}")

# Ask whether the user wants to update
choice = input("\nDo you want to update your username? (yes/no): ").lower()

if choice == "yes":

    new_username = input("Enter your new username: ")

    user1.set_username(new_username)

    print("\n--- Updated Profile ---")
    print(f"Username: {user1.get_username()}")

else:
    print("\nUsername remains unchanged.")