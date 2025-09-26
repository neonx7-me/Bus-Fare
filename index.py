class Vehicle:
    def __init__(self, fare_per_person):
        self.fare_per_person = fare_per_person

    def total_fare(self, passengers):
        return self.fare_per_person * passengers

bus = Vehicle(50)
people = int(input("Number of passengers: "))
print("Total Fare:", bus.total_fare(people))