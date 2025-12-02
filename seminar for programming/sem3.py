fruits = ("apple","banana","cherry")
print(fruits[0])
print(len(fruits))
print(fruits[-1])

fruits_2 = ("apple", "banana", "cherry", "orange", "kiwi", "melon", "mango")
print(fruits_2[2:5])
print(fruits[1])

x = list(fruits)
x[0] = "Kiwi"
fruits = tuple(x)
print(fruits)
y=list(fruits)
y[0] = "apple"
y.append("orange")
fruits = tuple(y)
print(fruits)
z=list(fruits)
z.insert(3, "lemon")
fruits=tuple(z)
print(fruits)
a = list(fruits)
a.remove("banana")
fruits = tuple(a)
print(fruits)
txt= "python"
print(txt)


