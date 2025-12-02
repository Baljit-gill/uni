def myfunc(firstname, lastname):
    print("Hello from a function")
    print(firstname,lastname)
    
myfunc("Baljit","Gill")

def func(x):
    return x+5
print(func(5))

def my_function(*student):
    print("The youngest pupil is " + student[2])
my_function("james","damian", "Terry")

class myfirst_class:
    y=3.1415926

obj1=myfirst_class()
print(obj1.y)

class Footballer:
    def __init__(self,name,club,salary,age):
        self.name = name
        self.club = club
        self.salary = salary
        self.age = age

class Human:
    def __init__(self,Fname,Sname):
        self.Fname = Fname
        self.Sname = Sname

class Employee(Human):
    pass   

class ProgrammingLanguage:
    def __init__(self, version):
        self.language_version = version
    def printname(self):
        print(self.language_version)

class Python(ProgrammingLanguage):
    pass

x = Python("3.7")
print(x) 

