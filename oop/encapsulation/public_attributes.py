class User:

    def __init__(self, username, email):
        self.username = username
        self.email = email

    def show_profile(self):
        print("\n--- Profile ---")
        print(f"Username: {self.username}")
        print(f"Email: {self.email}")

    def update_profile(self, new_username, new_email):
        self.username = new_username
        self.email = new_email


username = input("Enter your Username: ")
email = input("Enter your Email: ")

user1 = User(username, email)

user1.show_profile()

choice = input("\nDo you want to update your profile? (yes/no): ").lower()

if choice == "yes":

    new_username = input("Enter new Username: ")
    new_email = input("Enter new Email: ")

    user1.update_profile(new_username, new_email)

    print("\nProfile updated successfully!")
    user1.show_profile()

else:
    print("\nYour profile remains unchanged.")