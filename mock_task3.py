incomes = []
another_show = "y"

while another_show == "y": #while loop so this will keep looping until the input is 'n'
    adult = int(input("Enter number of adult tickets: "))
    child = int(input("Enter number of child tickets: "))

    total = (adult * 16) + (child * 5)
    print("Ticket income:", total, "pounds")

    incomes.append(total) #appends the list with the new calculated total

    if total < 500:
        print("Low sales")
    elif total <= 2000:
        print("Good sales")
    else:
        print("Excellent sales")

    another_show = input("Another show? (y/n): ")


shows_calculated = len(incomes)

highest = incomes[0]
for income in incomes:  #compares values in list to find highest income value
    if income > highest:
        highest = income

print("Shows calculated:", shows_calculated)
print("Highest ticket income:", highest, "pounds")
