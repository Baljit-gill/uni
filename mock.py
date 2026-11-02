#task 1

adult = 20
child = 10

total = (adult*15) + (child*5)

print("Total income: £", total)

if total < 500:
    print("low sales")
elif total > 2000:
    print("high sales")
else:
    print("Good sales")
