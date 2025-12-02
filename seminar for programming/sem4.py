a=50
b=10
c=20
d=20

if a>b:
    print("Hello world")

if a == b:
    print("yes")
else: 
    print("no")
    
if a==b:
    print("1")
elif a>b:
    print("2")
else:
    print('3')
    
if a==b and c==d:
    print("hello")  
    
if a==b or c==d:
    print("hello")

if 5>2:  print("Five is greater than two!")

if 5>2:   print("yes")
else:   print("no")

i=0
while i < 6:
    if i==3: 
        break
    i= i+1
    print(i)

i=1
while i<6:
    i+=1
    if i==3:
        break
    print(i)
    
i=1 
while i<6:
    print(i)
    i+=1
    if i == 6:
       print("i is no longer less than 6")
     
fruits = ["apples","banana","cherry"]  
index = 0
while index < len(fruits):
    print(fruits[index])
    index+=1

if fruits == "banana":
    index = index+1
    print(fruits)

x=0
fruits = ["apples","banana","cherry"]
while x != 1:
    x+=1
    print(fruits[x])