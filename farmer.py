# farmer class
class Farmer:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def plant_crops(self):
        print(f"{self.name} is planting crops.")

    def harvest_crops(self):
        print(f"{self.name} is harvesting crops.")

# Example usage
farmer_name = input("Enter the farmer's name: ")
farmer_age = int(input("Enter the farmer's age: "))
farmer = Farmer(farmer_name, farmer_age)
farmer2 = Farmer("John", 45)
farmer.plant_crops()
farmer.harvest_crops()
farmer2.plant_crops()
farmer2.harvest_crops()
