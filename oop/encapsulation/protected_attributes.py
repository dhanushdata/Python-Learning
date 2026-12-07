
class User:

    def __init__(self, username, email):
        self.username = username
        self._email = email

    def display_profile(self):
        print("\n--- User Profile ---")
        print("Username:", self.username)
        print("Email:", self._email)

    def update_email(self, new_email):
        self._email = new_email
        print("\nEmail updated successfully!")



username = input("Enter username: ")
email = input("Enter email: ")

user1 = User(username, email)

user1.display_profile()


choice = input("\nDo you want to update your email? (yes/no): ").lower()

if choice == "yes":
    new_email = input("Enter new email: ")
    user1.update_email(new_email)
    user1.display_profile()

# Try accessing the protected attribute
print("\nAccessing email outside the class:")
print(user1._email)