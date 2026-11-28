class User:
    def welcome(self):
        print("Welcome to LidShare!")


class Creator(User):
    def welcome(self):
        super().welcome()
        print("Welcome to Creator Studio!")


creator1 = Creator()
creator1.welcome()