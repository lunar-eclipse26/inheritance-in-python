class bus:
    def __init__(self, seating, kilometers, price):
        self.seating = seating
        self.kilometers = kilometers
        self.price = price

class total_fare(bus):
    def __init__(self, seating, kilometers, price):
        super().__init__(seating, kilometers, price)

    def __str__(self):
        return f"Total Fare: ${self.price}"

seats = int(input("How many seats are on the bus: "))
distance = int(input("How many km are you traveling: "))

total_price = seats * distance * 100
final_price = total_fare(seats, distance, total_price)

print(final_price)