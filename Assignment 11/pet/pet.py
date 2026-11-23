class Pet:
    def __init__(self, name, species):
        self.__name = name
        self.__species = species

    def set_name(self, name):
        self.__name = name

    def set_species(self, species):
        self.__species = species
    
    def get_name(self):
        return self.__name

    def get_species(self):
        return self.__species

