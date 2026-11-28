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