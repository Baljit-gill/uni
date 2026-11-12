
another = "y"

while another == "y":
    distance = float(input("Enter the distance: "))
    fuel = float(input("Enter the amount of fuel: "))

    consumption = fuel * 100 / distance
    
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


    
