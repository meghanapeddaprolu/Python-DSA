# calculator

# num1=10
# num2=0
# i=input("enter a method ")
# if i == "add":
#     print(num1+num2)
# elif i == "sub":
#     print(num1-num2)
# elif i == "div":
#   if num2==0:
#         print("any number cannot be divided by zero")
#   else:
#         print(num1/num2)
# elif i == "mul":
#     print(num1*num2)
# else:
#      print("not a method")

#printing odd and even numbers

# num1=int(input("enter a number:"))
# if num1%2==1:
#     print("it is an odd number")
# else:
#     print("it is an even number")


#plaindrome

# name="malayalam"
# if (name==name[::-1]):
#     print("it is a palindrome")


# name="madam"
# if(name==name[::-1]):
#     print("palindrome")

#counting of vowles

# name="HaRI SaI"
# count=0
# for i in range(len(name)):
#     if name[i]=="a" or name[i]=="e" or name[i]=="i"or name[i]=="o"or name[i]=="u":
#         count=count+1
# print(count)

# name="vignesh potharaj"
# vowels=["a","e","i","o","u"]
# count=0
# for ch in name:
#     if ch in vowels:
#         print(ch)
#         count=count+1
# print(count)

#counting of even and odd numbers in a list

# arr=[1,17,3,4,5,6,7,8,9,10]
# counteven=0
# countodd=0
# for i in range(len(arr)):
#     if arr[i]%2==1:
#         countodd=countodd+1
#     elif arr[i]%2==0:
#         counteven=counteven+1  
# print(countodd)         
# print(counteven)

#counting of highest number

# arr=[-1,-22,-33,-44,-5,-6,-7,-8,-9] 
# countmax=arr[0]
# countmin=arr[0]
# for num in arr:
#     if num>countmax:
#         countmax=num
#     elif num<countmin:
#         countmin=num
# print("max is :",countmax)
# print("min is :",countmin)

#read the numbers in a list in reverse order

# lst=[-1,-2,-3,-4,-5,-6,-7,-8]
# lst2=lst[::-1]
# for i in range(len(lst2)):
#     print(lst2[i])


#power of the number

# num=2
# power=int(input("enter the power"))
# result=num**power
# print(power)
# print(result)

# a=int(input("enter a number "))
# b=int(input("enter b number "))
# result=a**b
# print(a)
# print(b)
# print(result)

# a=int(input("enter a number "))
# b=int(input("enter b number "))
# count=1
# for i in range (b):
#     count=count*a
# print(count)


#factorial of a given number
  
# a=int(input("enter a number"))
# count=1
# for i in range(1,a+1):
#     count=count*i
# print(count) 

#fibonocci series

# n=6
# a=0
# b=1
# for i in range(n):
#     print(a,end=" ")
#     c=a+b
#     a=b
#     b=c

#fibonacci series printing the nth term

# n=6
# a=0
# b=1
# for i in range(n):
#     c=a+b
#     a=b
#     b=c    
# print(a)



#reverse of an integer

# num=int(input("enter a number: "))
# number=num
# res=0 
# while num>0:
#     rem=num%10
#     res=res*10+rem
#     num=num//10
# print(res)   
# if res==number:
#     print("it is a palindrome")
# else:
#     print("it is not a plaindrome")


#adding of elements in the integer
    
# n=1234
# result=0
# while n>0:
#     rem=n%10
#     result=result+rem
#     n=n//10
# print(result)


#taking the input for a list and adding those numbers

# arr=list(map(int,input("enter  ").split()))
# result=0
# for i in range(len(arr)):
#     result=result+arr[i]
# print(result)

#taking input for a listtt and printing it in the same line

# arr=list(map(int,input("enter  ").split()))
# for i in range(len(arr)):
#     print(arr[i],end=" ")


# n=5
# res=0
# for i in range(n):
#     res=res+2
# print(res)


#recursion :fibonacci series using recursion
# first=0
# second=1
# n=9
# for i in range(n+1):
#     print(first)
#     new=first+second
#     first=second
#     second=new

# factorial using recursion
# def factorial(n):
#     if n == 0 or n == 1:   # Base condition
#         return 1
#     else:
#         return n * factorial(n-1)   # Recursive call

# num = int(input("Enter a number: "))

# print("Factorial of", num, "is:", factorial(num))

#******finding duplicate values in an array


# arr=list(map(int,input("enter array").split()))
# flag=False
# for i in range(len(arr)):
#       if arr.count(arr[i])>1:
#           flag=True
          
# if flag:          
#         print("it is a bad array")
# else:
#         print("it is a good array")

#*** adding two elements and getting a desired output
# arr=[1,12,15,13]
# count=25
# for i in range(len(arr)):
#     for j in range(len(arr)):
#         if arr[i]+arr[j]==count:
#             print(arr[i],arr[j])


#counting continuos one's

# arr=[1,1,1,0,1,0,1,1,1,1]
# count=0
# continuos=0
# for i in range(len(arr)):
#     if arr[i]==1:
#       count=count+1
#       if  count>continuos:
#         continuos=count
#     else:
#         count=0
# print(continuos)

#finding second largest element in an array
# arr=[20,30,799,845]
# largest=arr[0]
# sec_lar=arr[1]
# for num in arr:
#     if num>largest:
#         sec_lar=largest
#         largest=num
        
#     elif num>sec_lar and num!=largest:
#         sec_lar=num 
# print(largest)
# print(sec_lar)



#printing a pattern
# 1
# 2 3
# 4 5 6
# 7 8 9 10

# n=4    
# num=1
# for rows in range(1,n+1):
#     for col in range(1,rows+1):
#         print(num,end=" ")
#         num=num+1
#     print()


# 1
# 1 2
# 1 2 3
# 1 2 3 4

# n=4
# num=1
# for rows in range(1,n+1):
#     for col in range(1,rows+1):
#         print(col,end=" ")
#         num=num+1
#     print()    

# *
# * *
# * * *
#* * * *

# n=4    
# num=1
# for rows in range(1,n+1):
#     for col in range(1,rows+1):
#         print("*",end=" ")
#         num=num+0
#     print()


# * * * *
# * * *
# * *
# *

# n=4    
# num=1
# for rows in range(1,n+1):
#     for col in range(rows,n+1):
#         print("*",end=" ")
#         num=num+0
#     print()


# * * * * 
# *     *
# *     *
# * * * * 
# n=4
# for row in range(n):
#     for col in range(n):
#         if row==0 or row==n-1 or col==0 or col==n-1:
#            print("*",end=" ")
#         else :
#             print(" ",end=" ")
#     print()

# * * * * 
#     *   
#   *
# * * * *


# n = 4
# for row in range(n):
#     for col in range( n):
#         if row == 0 or row == n-1:
#             print("*", end=" ")
#         elif col == n - row - 1:
#             print("*", end=" ")
#         else:
#             print(" ", end=" ")
#     print()
