from abc import ABC, abstractmethod

class animal(ABC):

    def move(self):
        pass

class human(animal):

    def move(self):
        print("I can walk and run")

class snake(animal):

    def move(self):
        print("I can crawl")

class Dog(animal):

    def move(self):
        print("I can bark")

class Lion(animal):

    def move(self):
        print("I can roar")


R = human()
R.move()

K = snake()
K.move()

L = Dog()
L.move()

M = Lion()
M.move()

