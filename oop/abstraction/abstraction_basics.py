from abc import ABC, abstractmethod


# Abstract parent class
class Content(ABC):

    # Abstract method: child classes must implement it
    @abstractmethod
    def upload(self):
        pass

    # Normal method: child classes inherit it
    def show_status(self):
        print("Content is ready")


# Concrete child class
class Lid(Content):

    def upload(self):
        print("Uploading short video...")


class LongLid(Content):

    def upload(self):
        print("Uploading long video...")


class Share(Content):

    def upload(self):
        print("Uploading story...")


# Create objects
lid = Lid()
long_lid = LongLid()
share = Share()


# Use inherited and implemented methods
contents = [lid, long_lid, share]

for content in contents:
    content.show_status()
    content.upload()
    print()