# inheritance
#single inheritance
'''class RBI (): #parent class
    cash=100000
    def available_cash (cls):
        #print ("available cash is", cls.cash)
        print ("available cash is",RBI.cash)
class SBI (RBI): #child-class-1
    pass
class HDFC (RBI):#child-class-2
    cash=50000
    def new_cash (cls):
        #print ("new cash is",cls.cash+cls.cash)
        print ("new cash is",cls.cash+RBI.cash)
a=HDFC()
a.available_cash()
a.new_cash()'''

#MULTIPLE INHERITANCE
'''class Father:
    def weight(self):
        weight = 60
        print("the father weight is", weight)
class Mother:
    def height(self):
        height = 5
        print("mother's height is", height)
class Child(Father, Mother):
    def DOB(self):
        dob = "24 June 2005"
        print("The DOB of child is", dob)
c = Child()
c.weight()
c.height()
c.DOB()'''


#MULTILEVEL
'''class Grandfather:
    def house(self):
        print("Grandfather's ACRES")
class Father(Grandfather):
    def car(self):
        print("Father's HOUSE")
class Child(Father):
    def bike(self):
        print("Child's CAR")
c = Child()
c.house()
c.car()
c.bike()'''

'''class Dogs:
    def info(self):
        print("All dogs are loyal animals")

class rottiweller(Dogs):
    def work(self):
        print("it behaves wild")

class GermanShepherd(rottiweller):
    def breed(self):
        print("it acts soo cuteeee")

d = GermanShepherd()
d.info()
d.work()
d.breed()'''

#the supper fuction use to give acsses to methods and propersties of a parent or sibling class
#the super fuction retruns the object that represtens the parent class
#inside a child (subclass)
#it allows to extend or override inheritend methods while still reusing parents functionality
#supper
'''class parent():
    def __init__(self,name):
        self.name=name
        print("parent class constructor")

class child(parent):
    def __init__(self,name,age):
        super().__init__(name)
        self.age=age
        print("child class constructor")
c = child("junnu",20)
print(c.name)
print(c.age)'''

#encapslation
#combine multiple units into singel unit is known it as a encapslation
#private date__
#protect data_
#public data
class parent():
    publicdata=10
    def method1 (self):
        print(self.publicdata)
class child(parent):
    def method2(self):
        print(self.publidata)
obj1=child()
obj1.method1()
obj1.method2()



































































