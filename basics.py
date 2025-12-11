#basic variables

# name=input("enter your name")
# age=int(input(" enter age"))
# roll_no=input("enter roll_no")
# print("my name is",name) 

#if-else condtion example

# if age>=18:
#        print("you are not eligible to vote")
# else:
#    print("you are eligible to vote") 
# if len(roll_no)>=2 or len(roll_no)<=7:
#      print("length is okay")
# else:
#      print("length is not okay")

#arithmetic operations

# num1=10 
# num2=20
# add=num1+num2
# sub=num1-num2
# mul=num1*num2
# div=num1/num2
# print(add)
# print(sub)
# print(mul)
# print(div)

#if-else condition

# pin="2006"
# pincode=int(input("enter a pin "))
# if pin==pincode:
#     print("same")
# else:
#     print("not same")

#if-elif-else condition

# age=int(input("enter your age  "))
# if age<=18:
#     print("you are a minor and unemployeed")
# elif age>=18 and age<=60:
#     print("you are an adult and employeed")
# else:
#     print("you are retired") 

#for loop

# for i in range(2,30,2):
#     print(i)

#while loop

# i=0
# while i<=10:
#     print(i)
#     i=i+2

#slicing and concatination of string

# name="meghana peddaprolu"
# print(len(name))
# print(name[:])
# print(name[:9])
# print(name[::-1])

# firstname="MeghAnA"
# lastname="pEddapRolu"
# fullname= firstname + " " + lastname
# print(fullname)

#string methods

# greet="hello!!"
# name="jaibabu!!"
# message=greet+""+name
# print(message)
# print(message*4)
# print(fullname.upper())
# print(fullname.lower())
# print(fullname.capitalize())
# print(fullname.title())
# print(fullname.swapcase())

#time complexity:
#time taken by the program for complete execution

#finding given element in an array
# arr=[23,45,67,89,98,0,35]
# n=35
# for i in range(len(arr)):
#     if n==arr[i]:
#         print("n is  present at ",i)
        
# arr=[23,45,67,89,98,0,35]
# n=int(input("enter :"))
# flag=False
# indx=0
# for i in range(len(arr)):
#     if n==arr[i]:
#         flag=True
#         indx=i
# if flag:
#     print("element is  found at" ,indx)
# else:
#     print("element is not found")

#2D-arrays

# mat=[[1,1,1],[4,5,6],[2,3,4],[7,7,7]]
# for row in range(len(mat)):
# print(len(mat))
#     for col in range(len(mat[row])):
#         print(mat[row][col],end=" ")
#     print()
    
# mat=[[1,1,1],[4,5,6],[2,3,4],[7,7,7]]
# result=0
# for row in range(len(mat)):
#     for col in range(len(mat[row])):
#         print(mat[row][col],end=" ")
#         result=result+mat[row][col]
#     print()
# print(result)
        


# mat=[[1,1,1],[4,5,6],[2,3,4],[7,7,7]]

# for row in range(len(mat)):
#     result=0
#     for col in range(len(mat[row])):
#         result=result+mat[row][col] 
#     print(result)


# mat=[[1,1,1],[4,5,6],[2,3,4]]
# res=0
# for row in range(len(mat)):
#     for col in range (len(mat[row])):
#         if row==col:
#             res=res+mat[row][col]
#     print(res)
    
 #type casting:converting one data type to another data type
 
 #coverting string to integer
 
# string="123" 
# string2="345"
# intstr1=int(string)
# intstr2=int(string2)
# print(intstr1+intstr2)

#converting integer to string

# integer1=123
# integer2=456
# string1=str(integer1)
# string2=str(integer2)
# print(string1+string2)

#printing palindrome with type casting

# num=input("enter the number :")
# new_num=str(num)
# palindrome=new_num[::-1]
# print(palindrome)
# if palindrome==new_num:
#     print("it is a palindrome")
# if palindrome!=new_num:
#     print("it is not a palindrome")

#converting integer to binary
# num=int(input("enter: "))
# binary=bin(num)[2:]
# for i in range(2,num):
#     print(binary)
        
#binary to integer  
# binary="111"
# num=int(binary,2)
# print(num)

#printing ascii values
# char="A"
# print(ord(char))

# num=65
# print(chr(num))

# arr=[-1,0,17,21,23,42,44,49]
# k=45
# lo=0
# high=len(arr)-1
# while lo<=high:
#     mid=(lo+high)//2
#     if arr[mid]==k:
#         print("element found")
#         break
#     elif k>arr[mid]:
#         lo=mid+1
#     elif k<arr[mid]:
#         high=mid-1 
        
# def binary(arr,lo,high,k):
#     if lo+high:
#         return-1
#     mid=(lo+high)//2
#     if arr[mid]==k:
#         return mid
#     elif arr[mid]<k:
#         return binary(arr,mid+1,high,k)
#     elif arr[mid,k]:
#         return binary(arr,lo,mid-1,k)
# arr=[-1,0,3,2,4,7,6,5,7,8,9]
# k=9
# print(binary(arr,0,len(arr)-1,k))
        
# arr=[2,3,4,5,6,7,7,7,7,8,9]
# target=7
# lo=0
# hi=len(arr)-1
# indx=-1
# while lo<=hi:
#     mid=(lo+hi)//2
#     if arr[mid]==target:
#         indx=mid
#         hi=mid-1
#     elif arr[mid]<target:
#         lo=mid+1
#     elif arr[mid]>target:
#         hi=mid-1
# print(indx)

# def even(element):
#     return element%2==0
# arr=[-1,0,17,21,23,42,44,49,50,52,23]  
# new_arr=list(filter(even,arr)) 
# print(new_arr)

# def even(element):
#     return element%2==0
# arr=[-1,0,17,21,23,42,44,49,50,52,23]  
# new_arr=list(map(lambda element:element%2==0,arr)) 
# print(new_arr)


#Merge-sort

# def divide(arr,lo,hi):
#     if lo>=hi:
#         return
#     mid=(lo+hi)//2
#     divide(arr,lo,mid)
#     divide(arr,mid+1,hi)
#     merge(arr,lo,mid,hi)
# def merge(arr,lo,mid,hi):
#     p1=lo
#     p2=mid+1
#     new_arr=[]
#     while p1<=mid and p2<=hi:
#         if arr[p1]<=arr[p2]:
#             new_arr.append(arr[p1])
#             p1=p1+1
#         else:
#             new_arr.append(arr[p2])    
#             p2=p2+1
#     while p1<=mid:
#         new_arr.append(arr[p1])
#         p1=p1+1
#     idx=lo
#     for i in range(len(new_arr)):
#         arr[idx]=new_arr[i]
#         idx=idx+1
# arr = [5, 2, 8, 1, 3]
# divide(arr, 0, len(arr) - 1)
# print(arr)