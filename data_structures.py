#tuple methods

# tup=("meghana",19,"a6","beautiful")
# lprint(name[0:19:2])ength=len(tup)
# print(length)
# print("meghana is ",tup[3])
# for i in range(length):
#     print(tup[i])

#adding a tuple to a list

# lst=["meghana","vignesh",19,20,("jaibabu","cutie")]
# lst[0]="pranavi"
# lst.append("aasvita")
# length=len(lst)
# print(length)
# for i in range(length):
#     print(lst[i])
# print(lst)

#List:

# methods of list

# lst=["meghana",19,"a6","female"]
# for i in range(len(lst)):
#     print(lst[i],end=" ")
# lst.append("vignesh")
# lst.insert(3,"priyanka")
# lst.remove("female")
# print(lst)

#adding two lists

# lst=[10,20,20,30,40,50,60]
# print(arr.count(20))
# lst1=[50,60,70,80,90]
# lst2=lst+lst1
# print(lst2*2)

#adding elements of a list

# arr=[1,2,3,4,5,6]
# res=0
# for i in range(len(arr)):
#     print(arr[i],end=" ")
#     res=res+arr[i]
# print(res)


# hashmap:
# it is data structure where elements are stored in key value pair 
# hashmap={"meghana":"23n31a04a6","pranavi":"23n31a0496","priyanka":"23n31a0493"}
# print(hashmap["meghana"])
# print(hashmap["priyanka"])
# hashmap["meghana"]="aasvita"
# print(hashmap["meghana"])
# print(hashmap)
# print(hashmap.get("priyanka"))
# hashmap.pop("pranavi")
# print(hashmap)
# print(hashmap.clear())

    
# manipulation functions:
# arr=[21,33,44,55,67,89,96,30,24,62,15,26]
# arr.sort()
# freq={}
# for i in range(len(arr)):
#     if arr[i] not in freq:
#         freq[arr[i]]=1
#     elif arr[i] in freq:
#         freq[arr[i]]+=1
# print(freq)

# sets:set is an data structure which only stores the unique elements
# arr=[23,57,89,99,9,32,44,21]
# new_arr=list(set(arr))
# if len(arr)==len(new_arr):
#     print("good array")
# else:
#     print("bad array")

# bit manipulation
# num1=5
# num2=4
# print(num1|num2)
# print(num1 & num2)
# print(num1 ^ num2)
# print(~num1)
# print(~num2)
# print(num1 << 1)
# print(num2 >> 2)
# print(num1 >> 2)
# print(num2 << 2)

# printing of even and odd numbers

# n=int(input())
# for i in range(n):
#     n=n+1
#     num=int(input())
#     new_num=1
#     if num&new_num==0:
#         print("even")
#     else:
#         print("odd")

# printing of 2 power n
# n=2
# power=int(input())
# print(n<<power-1)


# power=int(input())
# print(1<<power)

# stack
# stack is a linear data structure which follows LIFO loop and 
# time complexity of deleting and inserting of an element in stack is O(1)
# stck=[]
# stck.append(20)
# stck.append(22)
# stck.append(24)
# stck.append(25)
# stck.append(28)
# while stck:
#    print(stck[-1],end=" ")
#    stck.pop()

# stck=[]
# stck.append("m")
# stck.append("a")
# stck.append("l")
# stck.append("a")
# stck.append("y")
# stck.append("a")
# stck.append("a")
# stck.append("m")

# string="[{()}]" 
# stck=[]
# hashmap={')':'(','}':'{',']':'['}  
# flag=True
# for i in range(len(string)) :
#     if string[i] in "([{":
#         stck.append(string[i])
#     else:
#         if not  stck or stck[-1]!=hashmap[string[i]]:
#             flag=False
#             break
#         stck.pop()
# if flag:
#     print("valid")
# else:
#     print("invalid")
    
    
    
# Queue:Queue is a linear data structure which follows fifo principle
# time complexity:inserting a element in queue is O(1)----enqueue
#   deleting a element from a queue  is O(1)-----dequeue
  
# queue=[]
# queue.append(10)
# queue.append(20)
# queue.append(30)
# queue.append(40)
# queue.append(50)
# while queue:
#     print(queue[0],end=",")
#     queue.pop(0)
  
  
# queue=[]
# while queue:
#     print(queue[0],end=",")
#     queue.pop(0)

# def enqueue(ele):
#     queue.append(ele)
# def dequeue():
#     print(queue[0]) 
#     queue.pop(0)   
    
# queue=[]
# enqueue(10)
# enqueue(20)
# enqueue(30)
# enqueue(40)
# enqueue(50)

# dequeue()

# queue in the form of  stack
# stck1=[]
# stck2=[]
# def enqueue(ele):
#     stck1.append(ele)
    
# def dequeue():
#     if stck2==[]:
#         while stck1:
#           stck2.append(stck1[-1])
#           stck1.pop()
#     print(stck2[-1])  
#     stck2.pop() 

# enqueue(20)
# enqueue(40)
# enqueue(60)
# enqueue(80)

# dequeue()

# prefix sum:which stores the sum of the previous elements in the array

# arr=[10,30,20,40,50]
# count=0
# prefix_sum=[]
# for i in range(len(arr)):
#        count=count+arr[i]
#        prefix_sum.append(count)
# print(prefix_sum)       


# arr=[10,30,20,40,50]
# count=0
# prefix_sum=[]
# for i in range(len(arr)):
#        count=count+arr[i]
#        prefix_sum.append(count)
# print(count) 

# def suminrange(prefix,left,right):
#     if left==0:
#         return prefix[right]
#     else: 
#         return prefix[right]-prefix[left-1]
# arr=[10,20,30,40,50,60]
# prefix=[]
# prefix.append(arr[0])
# for i in range(1,len(arr)):
#     prefix.append(prefix[i-1]+arr[i])
# print(suminrange(prefix,0,3))
# print(suminrange(prefix,1,4))
# print(suminrange(prefix,2,3))


# sum of elements divisible by k

# carry-forward:it is a technique where we use it to carry our final 
# output to first to last and output can be updated at any point of time
# arr=[10,20,333,44,505,666]
# carry=[]
# maxi=arr[0]
# for i in range(len(arr)):
#     if maxi<arr[i]:
#         maxi=arr[i]
#         carry.append(maxi)
#     else: 
#         carry.append(maxi)
# print(carry)


# sub_arrays:a array itself is called as a sub_array
# sub_arrays are considered as continous elements in an array--- n*n+1/2

# arr=[1,2,3,4]
# for i in range(len(arr)):
#     for j in range(i,len(arr)):
#         for k in range(i,j+1):
#             print(arr[k],end=" ")
#         print()
        
# arr=[1,2,3,4]
# count=0
# for i in range(len(arr)):
#     for j in range(i,len(arr)):
#         for k in range(i,j+1):
#             count=count+arr[k]
# print(count)

# arr=[1,2,3,4]
# for i in range(len(arr)):
#     for j in range(i,len(arr)):
#         count=0
#         for k in range(i,j+1):
#             count=count+arr[k]
#             print(arr[k],end=" ")
#         print(count)
        
        

# arr=[-15,-20,-1,-3]
# max=arr[0]
# for i in range(len(arr)):
#     for j in range(i,len(arr)):
#         count=0
#         for k in range(i,j+1):
#             count=count+arr[k]
#             if max<count:
#                 max=count
                
# print(max)


# arr=[34,56,7,8]
# max=arr[0]
# for i in range(len(arr)):
#     count=0
#     for j in range(i,len(arr)):
#         count=count+arr[j]
#         if max<count:
#                 max=count
# print(max)

# arr=[20,20,30,40,50,20]
# k=10
# maxi=arr[0]
# for i in range(len(arr)):
#     count=0
#     for j in range(i,len(arr)):
#             count=count+arr[j]
#             if count>maxi and count<=k:
#                 maxi=count
                
# print(maxi)


# arr=[10,-2,-3,5]
# k=-1
# mini=arr[0]
# for i in range(1,len(arr)):
#     if mini>arr[i]:
#         mini=arr[i]
# maxi=mini
# for i in range(len(arr)):
#     count=0
#     for j in range(i,len(arr)):
#             count=count+arr[j]
#             if count>maxi and count<=k:
#                 maxi=count
                
# print(maxi)

# linked_listt:
# it is a linear data structure,it contains node 
# where my node consists of data and next reference
# here,each and every node is linked with the next node

# types of linked_listt
# 1.single linked_listt
# 2.double linked_listt
# 3.circular linked_listt

# 1.sinle linked_listt:
# insertion at head
# insertion at end
# insertion at postion
# deletion at head
# deletion at end
# deletion at position

# insertion at head:
# class Node:
#   def __init__(self,data):
#     self.data=data
#     self.next=None
# class Linkedlist:
#   def __init__(self) :
#     self.head=None
#   def InsertionAtHead(self,data)  :
#     new_node=Node(data)
#     new_node.next=self.head
#     self.head=new_node
#   def display(self):
#     temp=self.head
#     while temp!=None:
#       print(temp.data,end="->")
#       temp=temp.next
# l1=Linkedlist()
# l1.InsertionAtHead(10)
# l1.InsertionAtHead(20)
# l1.InsertionAtHead(30)
# l1.display()
   

# insertion at end:

# class Node:
#     def __init__(self, data):
#         self.data = data
#         self.next = None
# class LinkedList:
#     def __init__(self):                 
#         self.head = None
#     def InsertionAtEnd(self, data):
#         new_node = Node(data)
#         if self.head == None:           
#             self.head = new_node
#             return
#         temp = self.head
#         while temp.next:
#             temp = temp.next
#         temp.next = new_node
#     def display(self):
#         temp = self.head
#         while temp:
#             print(temp.data, end=" -> ")
#             temp = temp.next
#         print("None")
# ll = LinkedList()
# ll.InsertionAtEnd(10)
# ll.InsertionAtEnd(20)
# ll.InsertionAtEnd(30)
# ll.display()


#insertion at position
class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
class linkedlist:
    def __init__(self):
        self.head=None
    def insertAtPosition(self,data,position):
        new_node=Node(data)
        if position==0:
            new_node.next=self.head
            self.head=new_node
            return
        temp=self.head
        for i in range(position-1):
            if temp is None:
                print("position out of bounds")
                return
            temp=temp.next
        new_node.next=temp.next
        temp.next=new_node
    def display(self):
        temp=self.head
        while temp!=None:
            print(temp.data,end=">>")
            temp=temp.next
list1=linkedlist()
list1.insertAtPosition(10,0)
list1.insertAtPosition(20,1)
list1.insertAtPosition(30,2)
list1.display()

#Deletion at head:
class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
class linkedlist:
    def __init__(self):
        self.head=None
    def insertAtHead(self,data):
        new_node=Node(data)
        new_node.next=self.head
        self.head=new_node
    def deleteAtHead(self):
        if self.head==None:
            print("linked list is empty")
            return
        self.head=self.head.next
    def display(self):
        if self.head==None:
            print("linked list is empty")
            return
        temp=self.head
        while temp!=None:
            print(temp.data,end=">>")
            temp=temp.next
list1=linkedlist()
list1.insertAtHead(20)  
list1.display()
list1.deleteAtHead()
list1.display()