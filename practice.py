
# a=5
# b=2
# count=1
# for i in range(b):
#     count=count*a
# print(count)

# n=5
# res=1
# for i in range(1,n+1):
#     res=res*i
# print(res)

# n=10
# a=0
# b=1
# for i in range(10):
#     print(a)
#     c=a+b
#     a=b
#     b=c

# arr=[10,200,30006,40,50]
# count=arr[0]
# for num in arr:
#      if num>count:
#          count=num
# print(count)

# arr=[12,35,700,69,89]
# largest=arr[0]
# second_largest=float('-inf')
# for num in arr:
#     if num>largest:
#         largest=num
#     elif num>second_largest or num!=largest:
#         second_largest=num
# print(largest) 
# print(second_largest)   

# arr=[2,3,4,5,6]
# print(arr[::-1])

arr=[0,4,0,0,9,0,6,7,]
j=0
for i in range(len(arr)):
    if arr[i]!=0:
        arr[i], arr[j] = arr[j], arr[i]
        j+=1
print(arr)  

# i=0
# while i<=30:
#     print(i)
#     i=i+3

     