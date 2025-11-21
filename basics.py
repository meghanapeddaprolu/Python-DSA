#slicing and concatination of array

# name="meghana peddaprolu"
# print(len(name))
# print(name[:])
# print(name[:9])
# print(name[::-1])
# print(name[0:19:2])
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

# methods of list

# for i in range(len(lst)):
#     print(lst[i])
# lst=["meghana",19,"a6","female"]
# lst.append("vignesh")
# lst.insert(3,"priyanka")
# lst.remove("female")
# print(lst)

#sum of elements of list

# lst=[10,20,20,30,40,50,60]
# print(arr.count(20))
# lst1=[50,60,70,80,90]
# lst2=lst+lst1
# print(lst2*2)

#counting of even and odd numbers in a list

# arr=[1,2,3,4,5,6,7,8,9,10]
# counteven=0
# countodd=0
# for num in arr:
#     if num%2==1:
#         counteven=counteven+1
#     elif num%2==0:
#         countodd=countodd+1  
# print(counteven)         
# print(countodd)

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



lst=[-1,-2,-3,-4,-5,-6,-7,-8]
lst2=lst[::-1]
for i in range(len(lst2)):
    print(lst2[i])