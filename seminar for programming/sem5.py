#exercise 1
car = {
    "brand" : "Ford",
    "model": "Mustang", 
    "year": 1964
}
print(car['model'])

#exercise 2
car['year']=1999
print(car['year'])

#exercise 3
car['colour']='black'
print(car)

#exercise  4
car.pop('year')
print(car)

#exercise  5
car.clear()
print(car)

#exercise  6
fruits = {"apple","banana","cherry"}
if "apple" in fruits:
    print("yes")
else:
    print("no")
    
#exercise  7
fruits.add("blueberry")
print(fruits)

#exercise  8
more_fruits = ["orange", "mango", "grapes"]
fruits.update(more_fruits)
print(fruits)

#exercise 9
fruits.remove("cherry")
print(fruits)

#exercise 10
fruits.discard("apple")
print(fruits)

#exercise 11
names = ["john", "ala", "ilia", "sudan", "mercy"]
marks = [100, 200, 150, 80, 300]
for x in names:
    for y  in marks:
        print(x,y)

#exercise 13  
sample_dict = {
 'emp1': {'name': 'Jhon', 'salary': 7500},
 'emp2': {'name': 'Emma', 'salary': 8000},
 'emp3': {'name': 'Brad', 'salary': 500}
}

sample_dict["emp3"] == 8500
print(sample_dict)
# need to go over the solution of this exercise

#exercise 14
sample_dict = {
 "name": "Kelly",
 "age":25,
 "salary": 8000,
 "city": "New york"
}

sample_dict["city"] == "location"
print(sample_dict)