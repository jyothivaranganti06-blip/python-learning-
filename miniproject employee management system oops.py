
#creating a small employee management system using all four oop concepts
from abc import ABC, abstractmethod
class Employee(ABC):#ABC makes employee an abstract class
    def __init__(self,name,salary):
        self.name=name
        self.__salary=salary #salary is private #encapsulation
   
    def get_salary(self):
        return self.__salary
    @abstractmethod    #requires child classes to implement claculate_bonus
    def calculate_bonus(self):
       pass
    def display_details(self):
        print("name:",self.name)
        print("salary:",self.get_salary())
        print("bonus:",self.calculate_bonus())
        
class Developer(Employee):
    def calculate_bonus(self):
        bonus=self.get_salary()*10/100
        return bonus
    
class Manager(Employee):
    def calculate_bonus(self):
        bonus=self.get_salary()*20/100
        return bonus
    

d1=Developer("jyothi",40000)
m1=Manager("james",70000)
d1.display_details()
print("--------")
m1.display_details()
print("------------") 
