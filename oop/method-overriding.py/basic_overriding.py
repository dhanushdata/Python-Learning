class User:

    def __init__(self, username):
        self.username = username

    def welcome(self):
        print(f"Welcome to Lidshare! {self.username}")


class Creator(User):

    def welcome(self):
        print(f"Welcome to Lidshare Creator Studio! {self.username}")


username = input("Enter your username: ")

user1 = User(username)
creator1 = Creator(username)

print("\n--- User Profile ---")

user1.welcome()

print("\n --- Creator Profile ---")

creator1.welcome()