import Income #this calls the Imcome.py file 

incomes = []
another_show = "y"

while another_show == "y":
    adult = int(input("Enter number of adult tickets: "))
    child = int(input("Enter number of child tickets: "))

    total = Income.calculate_income(adult, child) #tells this code to use the function from Income.py 
    print("Ticket income:", total, "pounds")

    incomes.append(total) #appends the total into the list so they can figure out the number of shows

    if total < 500:
        print("Low sales")
    elif total <= 2000:
        print("Good sales")
    else:
        print("Excellent sales")

    another_show = input("Another show? (y/n): ")


shows_calculated = len(incomes)

highest = incomes[0]  # this for loop compares the values in the list to find out which is the hightest
for income in incomes:
    if income > highest:
        highest = income

print("Shows calculated:", shows_calculated)
print("Highest ticket income:", highest, "pounds")
