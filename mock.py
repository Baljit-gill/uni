adult = int(input("how many Adults: "))
child = int(input("how many children: "))

total = (adult*15) + (child*5)

print("Total income: £",total)

if total < 500:
    print("low sales")
elif total < 2000:
    print("high sales")
else:
    print("good sales")


