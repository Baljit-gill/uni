def calculate_income(adult, child):
    total = (adult * 15) + (child * 5)
    return total


incomes = []
another_show = "y"

while another_show == "y":
    adult = int(input("Enter number of adult tickets: "))
    child = int(input("Enter number of child tickets: "))

    total = calculate_income(adult, child)
    print("Ticket income:", total, "pounds")

    incomes.append(total)

    if total < 500:
        print("Low sales")
    elif total <= 2000:
        print("Good sales")
    else:
        print("Excellent sales")

    another_show = input("Another show? (y/n): ")


shows_calculated = len(incomes)

highest = incomes[0]
for income in incomes:
    if income > highest:
        highest = income

print("Shows calculated:", shows_calculated)
print("Highest ticket income:", highest, "pounds")
