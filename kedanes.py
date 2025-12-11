#kedanes:in an array or list ,if the current sum
# is less than zero then make your current sum as zero
#used to reduce time complexity in sub arrays 
# if current sum is negative then it makes current sum as zero
# arr=[-2,-1,0,1,2]
# arr[0]=-2
# current=0
# maxi=0
# for i in range(len(arr)):
#     current=current+arr[i]
#     maxi=max(maxi,current)
#     if current<0:
#         current=0
# print(maxi)

# arr=[-2,-1,0,1,2]
# arr[0]=-2
# k=3
# current=0
# maxi=0
# for i in range(len(arr)):
#     current=current+arr[i]
#     maxi=max(maxi,current)
#     if current<0:
#         current=0
# print(maxi)

##find the length using kedanes algorithm
# arr=[-2,-1,0,1,2]
# arr[0]=-2
# k=3
# length=0                         
# for i in range(len(arr)):
#     sum=0
#     for j in range(len(arr)):
#         sum=sum+arr[j]
#         if sum<=k:
#             if length<j-i+1:
#                 length=j-i+1
# print(length)


#sliding window:it is used in sub-arrays to find the sum of 
# continuos elements with in the given window size

# arr=[1,2,3,4,5,6,7,8,9]
# k=4
# n=len(arr)
# window_sum=0
# for i in range(k):
#     window_sum=window_sum+arr[i]
#     max_sum=window_sum
# for i in range(n-k):
#   window_sum=window_sum-arr[i]+arr[i+k]
# max_sum=max(max_sum,window_sum)
# print(max_sum)