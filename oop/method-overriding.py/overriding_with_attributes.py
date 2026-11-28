class User:
    def __init__(self, username, email):
        self.username = username
        self.email = email

    def welcome(self):
        print(f"Welcome to LidShare, {self.username}!")


class Creator(User):
    def welcome(self):
        print(f"Welcome to Creator Studio, {self.username}!")


username = input("Enter username: ")
email = input("Enter email: ")

creator1 = Creator(username, email)

print("\nCreator Profile")
print("Username:", creator1.username)
print("Email:", creator1.email)

creator1.welcome()