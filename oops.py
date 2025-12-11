#oops:object -oriented programming structure
#opps consists of classes,objects,constructors and methods

#class:class is a blueprint of the entire code
#object:object is a house build from the blueprint 
# using objects, methods and attributes are accessed

#constructor:constructor is used to execute our code automatically,
# in python we have a default constructor called "__init".
#constructor consits of  atleast single parameter called self

#self:self is keyword which refers to the current instance

#method:methods are the functions which are created inside the class block


# class students:
#     name="meghana"
#     roll="a6"
#     year="3rd year"
# s1=students
# print(s1.name)
# print(s1.roll)
# print(s1.year)

# class students:
#     def __init__(self,sname,sroll,syear):
#         self.name=sname
#         self.roll=sroll
#         self.year=syear
# s1=students("meghana","a6","3rdyear")
# s2=students("priyanka","93","3rdyear")
# s3=students("pranavi","96","3rdyear")
# print(s1.name,s1.roll,s1.year)
# print(s2.name,s2.roll,s2.year)
# print(s3.name,s3.roll,s3.year)
        
# class students:
#     def __init__(self,sname,sroll,syear):
#         self.name=sname
#         self.roll=sroll 
#         self.year=syear
#     def aboutstudent(self):
#         print(self.name,self.roll,self.year)
# s1=students("meghana","a6","3rdyear")
# s2=students("priyanka","93","3rdyear")
# s3=students("pranavi","96","3rdyear")
# s1.aboutstudent()
# s2.aboutstudent()
# s3.aboutstudent()

# class pen:
#     def __init__(self,type,color,brand,prize):
#         self.type=type
#         self.color=color
#         self.brand=brand
#         self.prize=prize
#     def aboutpen(self):
#         print(self.type,self.color,self.brand,self.prize)
# p1=pen("ball","red","classmate","$5")
# p2=pen("gel","black","cello","$10")
# p3=pen("ball","blue","classmate","$15")
# p1.aboutpen()
# p2.aboutpen()
# p3.aboutpen()

#4 pillars of oops:
#1.abstraction
#2.encapsulation
#3.polymorphism
#4.inheritence

#inheritence:
class parent:
    def _init_(self):
        print("parent")
    def parent1(self):
        print("I'm parent1")
    def parent2(self):
        print("I'm parent2")
    
class child(parent):
    def child1(self):
        print("I'm child 1")
    def child2(self):
        print("I'm child 2")
c1=child()
c1.child1()
c1.parent1()


#encapsulation:
# class Bank:
#     def __init__(self,amount):
#         self.balance=amount
#     def debit(self,amount):
#         self.balance-=amount
#         print("amount debited: ",amount)
#         print("total: ",self.balance)
#     def credit(self,amount):
#         self.balance+=amount
#         print("amount credited: ",amount)
#         print("total: ",self.balance)
        
# user=Bank(5000)
# user.balance=10000
# print(user.balance)
# user.debit(5000)
# user.credit(1000)
     
# class Bank:
#     def __init__(self,amount):
#         self.__balance=amount
#     def debit(self,amount):
#         self.__balance-=amount
#         print("amount debited: ",amount)
#         print("total: ",self.printbalance())
#     def credit(self,amount):
#         self.__balance+=amount
#         print("amount credited: ",amount)
#         print("total: ",self.printbalance())
        
#     def printbalance(self):
#         return self.__balance
        
# user=Bank(10000)
# user.balance=10000
# print(user.balance)
# user.debit(500)
# user.credit(1000)
    
#polymorphism:
#Overloading:same method name with different behaviour
#same function name with different behaviours
# class poly:
#     def add(self,num1,num2):
#         return num1+num2

# p1=poly() 
# print(p1.add(10,35))    
# print(p1.add("meghana is"," beautiful"))    
        
# class poly:
#     def add(self,num1,num2):
#         return num1+num2

# print(poly().add(1,2))
# print(poly().add("meghana is ","CUTE"))
    
#method overriding:
# class dog:
#     def sound(self):
#         print("dog sound")
        
# class cat(dog):
#     def sound(self):
#         super().sound()
#         print("cat sound")
        
# c=cat()
# c.sound()












# class student:
#     def __init__(self,name,age):
#        self.name=name
#        self.age=age
        
#     def study(self):
#         print(self.name,"is studying")
        
# s1=student("meghana",19)
# s2=student("priyanka",21)
# s1.study()
# s2.study()

# class BankAccount:
#     def __init__(self, balance):
#         self.balance = balance
#         self.pin = 1234
#         self.password = "abcd123"
    
#     def get_password(self):
#         return self.password

# # Creating object outside the class
# account = BankAccount(1000)

# print(account.balance)        # prints 1000
# print(account.get_password()) # prints abcd123
