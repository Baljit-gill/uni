def  calculate_consumption(distance,fuel):
    consumption = fuel * 100 / distance
    return consumption


cars = []
another = "y"

while another == "y": #loops until another = 'n'
    distance = float(input("Enter the distance: "))
    fuel = float(input("Enter the amount of fuel: "))

    consumption = calculate_consumption(distance,fuel)
    cars.append(consumption)
    
    if consumption < 6:
        print("Fuel Consumption:",consumption,"litres per 100 KM")
        print("Economical car")
    elif consumption > 10:
        print("Fuel Consumption:",consumption,"litres per 100 KM")
        print("Thirsty car")
    else:
        print("Fuel Consumption:",consumption,"litres per 100 KM")
        print("Average Car")

    another = input("Another Car? y/n: ")

num_of_cars = len(cars) # length of list 
lowest = cars[0]

for car in cars: #compares values to find lowest
    if car < lowest:
        lowest = car


print("Cars calculated:",num_of_cars)
print("Fuel Consumption:",lowest,"litres per 100 KM")
