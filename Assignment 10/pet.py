class Pet:

    # An initializer that runs the instances
    # of the pet information
    def __init__(self, name, pet, age):

        self.__name = name
        self.__pet = pet
        self.__age = age

    # Mutators that sets and stores the value
    # of the pets information
    def set_name(self, name):
        self.__name = name

    def set_pet(self, pet):
        self.__pet = pet

    def set_age(self, age):
        self.__age = age

    
    # Accessors that returns the value
    # of the pets information
    def get_name(self):
        return self.__name
    
    def get_pet(self):
        return self.__pet
    
    def get_age(self):
        return self.__age