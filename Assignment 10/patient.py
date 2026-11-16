class Patient:

    def __init__(self, name, mid_name, last_name, pat_address, pat_city, 
                 pat_state, pat_phone_number, pat_zip_code, 
                 emer_contact, emer_number):
        self.__name = name
        self.__mid_name = mid_name
        self.__last_name = last_name
        self.__pat_address = pat_address
        self.__pat_phone_number = pat_phone_number
        self.__pat_city = pat_city
        self.__pat_state = pat_state
        self.__pat_zip_code = pat_zip_code
        self.__emer_contact = emer_contact
        self.__emer_number = emer_number

    def set_name(self, name):
        self.__name = name

    def set_mid_name(self, mid_name):
        self.__mid_name = mid_name

    def set_last_name(self, last_name):
        self.__last_name = last_name

    def set_pat_address(self, pat_address):
        self.__pat_address = pat_address

    def set_pat_city(self, pat_city):
        self.__pat_city = pat_city

    def set_pat_state(self, pat_state):
        self.__pat_state = pat_state

    def set_pat_zip_code(self, pat_zip_code):
        self.__pat_zip_code = pat_zip_code

    def set_emer_contact(self, emer_contact):
        self.__emer_contact = emer_contact

    def set_emer_number(self, emer_number):
        self.__emer_number = emer_number

    def set_pat_phone_number(self, pat_phone_number):
        self.__pat_phone_number =  pat_phone_number

    def get_name(self):
        return self.__name

    def get_mid_name(self):
        return self.__mid_name

    def get_last_name(self):
        return self.__last_name

    def get_pat_address(self):
        return self.__pat_address

    def get_pat_phone_number(self):
        return self.__pat_phone_number

    def get_pat_city(self):
        return self.__pat_city

    def get_pat_state(self):
        return self.__pat_state

    def get_pat_zip_code(self):
        return self.__pat_zip_code

    def get_emer_contact(self):
        return self.__emer_contact

    def get_emer_number(self):
        return self.__emer_number

    def __str__(self):
        return (f"First Name: {self.__name}\n"
                f"Middle Name: {self.__mid_name}\n"
                f"Last Name: {self.__last_name}\n"
                f"City: {self.__pat_city}\n"
                f"State: {self.__pat_state}\n"
                f"ZIP: {self.__pat_zip_code}\n"
                f"Phone: {self.__pat_phone_number}\n"
                f"Emergency Contact: {self.__emer_contact}\n"
                f"Emergency Phone: {self.__emer_number}")
    


    

    