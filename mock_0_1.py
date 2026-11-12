#task 1

weight = float(input("enter weight of parcel:  "))
cost = weight * 2.50
if weight  < 2:
    print(cost, "light" )

if weight > 10:
    print(cost , "heavy")
    
else:
    print(cost, "standard")


