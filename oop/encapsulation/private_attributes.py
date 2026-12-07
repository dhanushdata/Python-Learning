class User:

    def __init__(self, username, email, password):
        self.username = username
        self._email = email
        self.__password = password

    def show_profile(self):
        print("\n--- Profile ---")
        print(f"Username: {self.username}")
        print(f"Email: {self._email}")

    def change_password(self, new_password):
        self.__password = new_password
        print("\n--- Password changed successfully ---")


username = input("Enter your username: ")
email = input("Enter your email: ")
password = input("Enter your password: ")

user1 = User(username, email, password)

user1.show_profile()

choice = input("\nDo you want to change your password (yes/no): ").lower()

if choice == "yes":

    new_password = input("Enter new password: ")
    user1.change_password(new_password)

# Try accessing the private attribute
print("\nTrying to access private attribute")

print(user1.__password)