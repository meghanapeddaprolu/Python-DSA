#functions

#without parameter without return type

# def name():
#     a=15
#     b=5
#     print(a+b)
#     print("meghana")
# name()
# def meg():
#     c=3
#     d=11
#     print(c+d)
# meg()
# name()

#with parameter without return type

# def add(a,b):
#     print(a+b)
#     print("meg")
# add(10,20)

# def add(a,b):
#     print(a+b)
#     print("meg")
# a=10
# b=20
# add(a,b)

# def add(a,b):
#     print(a+b)
#     print("meg")
# num1=10
# num2=10
# add(num1,num2)

#without parameter with returntype
# def add():
#     a=10
#     b=20
#     return "a+b"
# print(add())

#with parameter with return type
# def add(a,b,c):
#     return a+b+c
# print(add("meghana","143","shawarma"))
# print(add(10,20,30))


# greatest of all the numbers

# def greatest(a,b,c):
#     if a>b and a>c:
#         print("a is greater")
#     elif b>a and b>c:
#         print("b is greater")
#     elif c>a and c>b:
#         print("c is greater")
# (greatest(22,45,10))


#with return type

# def greatest(a,b,c):
#     if a>b and a>c:
#         return "a is greater"
#     elif b>a and b>c:
#         return "b is greater"
#     elif c>a and c>b:
#         return "c is greater"
# result=greatest(12,55,89)
# print(result)

#power of 2

# def power(n):
#     count=1
#     for i in range (n):
#         count=count*2
#     print(count)
# n=int(input("enter: "))
# power(n)
  
#with return type
  
# def power(n):
#     count=1
#     for i in range (n):
#         count=count*2
#     return count
# n=int(input("enter: "))
# print(power(n))



#factorial

# n=int(input("enter a number: "))
# fact=1
# for i in range(1,n+1):
#     fact=fact*i
# print(fact)

# #factorial using functions
# def fact(n):
#     count=1
#     for i in range(1,n+1):
#         count=count*i
#     print(count)
# fact(4)
 
# #factorial using return type
# def fact(n):
#     count=1
#     for i in range(1,n+1):
#         count=count*i
#     return count
# n=int(input("enter a number: "))
# print(fact(n))

