distance = 400
fuel = 22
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
