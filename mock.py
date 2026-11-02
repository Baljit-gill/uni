adult = 100
child = 40

total = (adult*15) + (child*5)

print("Total income: £", total)

if total < 500:
    print("low sales")
elif 500 <= total <= 2000:
    print("good sales")
else:
    print("high sales")