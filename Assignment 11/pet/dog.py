from pet import Pet

class Dog(Pet):
    def __init__(self, name):
        super().__init__(name, "Dog")

    def make_sound(self):
        return 'Woof!'