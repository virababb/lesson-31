from abc import ABC, abstractmethod

class absclass(ABC):

    def print(self, x):
        print("passed value", x)

    @abstractmethod
    def task(self):
        print("I am inside an Absclass task")

class testclass(absclass):
    def task(self):
        print("We are inside testclass subclass task")

test_object = testclass()
test_object.task()
test_object.print(100)