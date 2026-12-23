class User:

    def __init__(self, username):
        self._username = username

    @property
    def username(self):
        return self._username

    @username.setter
    def username(self, new_username):

        if not new_username:
            print("Username cannot be empty")
            return

        self._username = new_username


username = input("Enter your username: ")

user = User(username)

print(f"\nYour username is {user.username}")

choice = input("\nDo you want to change your username (yes or no): ").lower()

if choice == "yes":

    new_username = input(f"What's your new username {user.username}: ")
    user.username = new_username

    print(f"\nYour new username is {user.username}")

elif choice == "no":
    print("Aborted successfully")

else:
    raise ValueError