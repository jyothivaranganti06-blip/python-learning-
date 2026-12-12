#class: a class is a blueprint for creating objects 
class student:
    pass
s1=student()
print(s1)




class student:
    pass
s1=student()
s1.name="jyothi"
s1.age=20
print(s1.name)
print(s1.age)

class student:
    pass
s1=student()
s1.name="jyothi"
s1.age=20

s2=student()
s2.name="james"
s2.age=20
print(s1.name,s1.age)
print(s2.name,s2.age)

class employee:
    pass
e1=employee()
e1.name="jyothi"
e1.salary=30000
e2=employee()
e2.name="sampath"
e2.salary=40000

print("Name:",e1.name,"\nSalary:",e1.salary)
print("Name:",e2.name,"\nSalary:",e2.salary)

#__init__() and self()
class Employee:
    def __init__(self,name,salary):
        self.name=name
        self.salary=salary
e1=Employee("jyothi",40000)
e2=Employee("sampath",50000)
print(e1.name,e1.salary)
print(e2.name,e2.salary)

class student:
    def __init__(self,name,marks,age):
        self.name=name
        self.marks=marks
        self.age=age
s1=student("jyothi",89,20)
s2=student("juhoon",78,19)
s3=student("james",89,20)
print(s1.name,s1.marks,s1.age)
print(s2.name,s2.marks,s2.age)
print(s3.name,s3.marks,s3.age)

#instance method: is a function written inside a class that works with an object's data
class Animals:
    def __init__(self,pet,sound):
        self.pet=pet
        self.sound=sound

    def display(self):
            print("pet:",self.pet)
            print("sound:",self.sound)
a1=Animals("cat","meow")
a2=Animals("dog","bow")
a1.display()
a2.display()

#adding a method that returns a value
class Rectangle:
    def __init__(self,length,width):
        self.length=length
        self.width=width
    def calculate_area(self):
          Area=self.length*self.width
          return Area
r1=Rectangle(23,6)
r2=Rectangle(2,9)
print(r1.calculate_area())
print(r2.calculate_area())

#class variables vs instance variables
#instance variables: belong to individual objects. Each object can have different values
class Employees :
    company="Google"
    def __init__(self,name,salary):
        self.name=name
        self.salary=salary
e1=Employees("jyothi",75000)
e2=Employees("Adithya",65000)
print(e1.name)
print(e1.salary)
print(e1.company)

print(e2.name)
print(e2.salary)
print(e2.company)

#inheritance:means one class can reuse the properties and methods of another class

class Animal:
    def eat(self):
        print("this animal is eating")
class Dog (Animal):
    def bark (self):
        print("dog is barking")
d1=Dog()
d1.eat()
d1.bark()

#inheritance with __init__() :a child class can also inherit attributes from its parent
class Animal:
    def __init__(self,name):
        self.name=name
class Dog (Animal):
    def bark (self):
        print(self.name, "is barking")
d1=Dog("YEONTAN")
d1.bark()

class Person:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def display(self):
        print("name:",self.name)
        print("age:",self.age)
class Student(Person):
    def study(self):
        print("student is studying")
s1=Student("jyothi",20)
s1.display()
s1.study()

#multiple inheritance
class Father:
    def skills(self):
        print("gardening")
class Mother:
    def talent (self):
        print("cooking")

class Child(Father,Mother):
    pass
c1=Child()
c1.skills()
c1.talent()

class Camera:
    def take_photo(self):
        print("Taking a photo")
class  Music_player:
    def music(self):
        print("plays music")
class Smart_phone(Camera,Music_player):
    def make_call(self):
        print("making a call")

s1=Smart_phone()
s1.take_photo()
s1.music()
s1.make_call()


class Father:
    def work(self):
        print("father is working")
class Mother:
    def cook(self):
        print("mother is cooking")
class Child(Father,Mother):
    def study(self):
        print("studying")
c1 = Child()
c1.work()
c1.cook()
c1.study()

#multi-level inheritance : means a class inherits from another child class, creating a chain of inheritance
class Grandfather:
    def  property(self):
        print("Grandfather owns a land")
class Father(Grandfather):
    def business(self):
        print("Father runs a business")
class Child(Father):
    def study(self):
        print("child is studying")

c1 = Child()
c1.property()
c1.business()
c1.study()

class Animal:
    def eat(self):
        print("Animal is eating")
class Dog(Animal):
    def bark(self):
        print("Dog is barking")
class Puppy(Dog):
    def play(self):
        print("puppy is playing")
p1 = Puppy()
p1.eat()
p1.bark()
p1.play()

#hierarchical inheritance:one parent class has multiple child classes

class Animal:
    def eat(self):
        print("Animal is eating")
class Dog(Animal):
    def bark(self):
        print("dog is barking")
class Cat(Dog):
    def meow(self):
        print("cat is meowing")

c1 = Cat()
d1 = Dog()

c1.eat()
c1.meow()

d1.eat()
d1.bark()

class Vehicle:
    def start(self):
        print("vehicle is starting")
class Car(Vehicle):
    def drive(self):
        print("car is driving")
class Bike(Vehicle):
    def ride(self):
        print("bike is riding")

c1 = Car()
b1 = Bike()

c1.start()
c1.drive()

b1.start()
b1.ride()

#hybrid inheritance:it is a combination of two or more types of inheritance

class Person:
    def show_person(self):
        print("Iam a person")
class Student(Person):
    def study(self):
        print("I am studying")
class Employee(Person):
    def work(self):
        print("I am working")
class WorkingStudent(Student, Employee):
    def manage(self):
        print("I manage work and studies")
w1 = WorkingStudent()

w1.show_person()
w1.study()
w1.work()
w1.manage()

class Device:
    def power_on(self):
        print("Device is ON")
class Phone(Device):
    def call(self):
        print("making a call")
class Camera(Device):
    def photo(self):
        print("taking a photo")
class SmartPhone(Phone,Camera):
    def internet(self):
        print("internet is connected")
s1 = SmartPhone()

s1.power_on()
s1.call()
s1.photo()
s1.internet()

#Method Overriding: c child class provides its own version of a method already defined in its parent class
class Animal:
    def sound(self):
        print("Animal make sound")
class DOg(Animal):
    def sound(self):
        print("Dog barks")
a1 = Animal()
d1 = DOg()

a1.sound()
d1.sound()

class Vehicle:
    def start(self):
        print("vehicle is starting")
class Car(Vehicle):
    def start(self):
        print("car starts with a key")
v1 = Vehicle()
c1 = Car()

v1.start()
c1.start()

#super: is used in a child class to access methods or the constructor (__init__)of its parent class

class Person:
    def __init__(self,name,age):
        self.name=name
        self.age=age
class Student(Person):
    def __init__(self,name,age,marks):
        super().__init__(name,age)
        self.marks=marks
s1=Student("jyothi",20,89)
print(s1.name)
print(s1.age)
print(s1.marks)

class Animal:
    def sound(self):
        print("animal makes a sound")
class Dog(Animal):
    def sound(self):
        super().sound()
        print("dog barks")
d1=Dog()
d1.sound()

class Employee:
    def __init__(self,name,salary):
        self.name=name
        self.salary=salary
class Manager(Employee):
    def __init__(self,name,salary,department):
        super().__init__(name,salary)
        self.department=department
m1=Manager("jyothi",50000,"IT")
print(m1.name)
print(m1.salary)
print(m1.department)

#Encapsulation: means wrapping data and methods together inside a class and controlling how that data is accessed
#public,protected,private
#public: can de accessed normally #name
# protected: intended for internal use and subclasses  #_name
# private: name-mangled to discourage direct access  #__name

# example of private variables
class BankAccount:
    def __init__(self,balance):
        self.__balance=balance
    def show_balance(self):
        print("Balance:",self.__balance)  
account=BankAccount(5000)
account.show_balance()

#another example
class Password:
    def __init__(self,pin):
        self.__pin=pin
    def show_pin(self):
        print("pin is:",self.__pin)
password=Password("jyo12345")
password.show_pin()

#updating private data using methods
class BankAccount:
    def __init__(self,balance):
        self.__balance=balance
    def deposit(self,amount):
        if amount>0:
            self.__balance+=amount
            print("money deposited")
        else:
            print("invalid amount")
    def show_balance(self):
        print("Balance:",self.__balance)
account=BankAccount(5000)
account.deposit(1000)
account.show_balance()

class Student:
    def __init__(self,marks):
        self.__marks=marks
    def update_marks(self,new_marks):
        if 0 <=new_marks<=100:
            self.__marks=new_marks
            print("marks updated")
        else:
            print("invalid marks")
    def show_marks(self):
        print("marks:",self.__marks)
m=Student(85)
m.update_marks(95)
m.show_marks()

#polymorphism:means many forms
#example
class Dog:
    def sound(self):
        print("dog barks")
class Cat:
    def sound(self):
        print("cat meows ")
class Cow:
    def sound(self):
        print("cow moos")
d1=Dog()
c1=Cat()
c2=Cow()

d1.sound()
c1.sound()
c2.sound()

#polymorphism using a common function
#example
class Dog:
    def sound(self):
        print("Barking")
class Cat:
    def sound(self):
        print("meowing")
def make_sound(animal):
    animal.sound()
d1=Dog()
c1=Cat()
make_sound(d1)
make_sound(c1)

#polymorphism using built-in functions
#python len() function behaves differently depending on the object
print(len("python"))
print(len([10,20,30]))
print(len({"name": "jyothi","age":20}))

class Car:
    def move(self):
        print("car is driving")
class Boat:
    def move(self):
        print("boat is sailing")
class Airplane:
    def move(self):
        print("airplane is flying")
c1=Car()
b1=Boat()
a1=Airplane()
def transport(vehicle):
    vehicle.move()
transport(c1)
transport(b1)
transport(a1)

# payment system
class UPI:
    def pay(self,amount):
        print("paid",amount,"using UPI")
class CreditCard:
    def pay(self,amount):
        print("paid",amount,"using creditcard")
class Cash:
    def pay(self,amount):
        print("paid",amount,"using cash")
def make_payment(payment_method):
    payment_method.pay(500)

p1=UPI()
p2=CreditCard()
p3=Cash()
make_payment(p1)
make_payment(p2)
make_payment(p3)

#abstraction : means hiding unnecessary implementation details and showing only the essential features to the user
from abc import ABC, abstractmethod 
class Animal(ABC):
    @abstractmethod
    def sound(self):
        pass
class Dog(Animal):
    def sound(self):
        print("dog barking")
class Cat(Animal):
    def sound(self):
        print("cat meowing")
d1=Dog()
c1=Cat()

d1.sound()
c1.sound()
#example
from abc import ABC, abstractmethod
class Shape(ABC):
    @abstractmethod
    def area(self):
        pass
class Rectangle(Shape):
    def __init__(self,length,width):
        self.length=length
        self.width=width
    def area(self):
        return self.length*self.width
r1=Rectangle(10,5)
print("Area:",r1.area())
 
#Appliances
from abc import ABC,abstractmethod
class Appliance(ABC):
    @abstractmethod
    def turn_on(self):
        pass
class Fan(Appliance):
    def turn_on(self):
        print("Fan starts rotating")
class AC(Appliance):
    def turn_on(self):
        print("AC starts cooling")
class WashingMachine(Appliance):
    def turn_on(self):
        print("washing machine starts washing")

f1=Fan()
a1=AC()
w1=WashingMachine()
f1.turn_on()
a1.turn_on()
w1.turn_on()
