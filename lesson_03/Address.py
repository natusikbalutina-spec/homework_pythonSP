class Address:
    def __init__(self, index, city, street, house, apartment_number):
        self.index = index
        self.city = city
        self.street = street
        self.house = house
        self.apartment_number = apartment_number

    def formatted_Address(self):
        return (
            f"{self.index}, {self.city}, "
            f"{self.street}, {self.house} - {self.apartment_number}"
        )
