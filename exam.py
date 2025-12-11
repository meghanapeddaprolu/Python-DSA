# n =int(input())
# for i in range(n):
#     toolong = input()
#     if len(toolong)>10 :
#        abbrevation=toolong[0]+str(len(toolong)-2)+toolong[-1]
#        print(abbrevation)
#     else:
#        print(toolong)
    
# string1=input() 
# string2=input()   
# if len(string1)==len(string2) and  string1.lower()>string2.lower():
#     print("1")
# elif len(string1)==len(string2) and string1.lower()<string2.lower(): 
#      print("-1")
# else:
#     print("0")

# string=input()
# print (string[0].upper()+string[1:])
# n=int(input())
# for i in range(n):
#     a,b=str(input()).split()
#     if len(a)==3:
#       new_a=b[0]+a[1:]
#     if len(b)==3:
#        new_b=a[0]+b[1:]
#     print(new_a,end=" ")
#     print(new_b)

# n=int(input())
# for i in range (n):
#     password=str(input())
#     strong_pass=password.lower()
#     for i in strong_pass:
#         num=1
#         strong_pass=strong_pass[1:]!=num
#         num=num+1
#         for i in range(num):
#             a=0
#             b=1
#             c=a+b
# print(strong_pass)

# #leetcode

# def is_palindrome(number):
#     num = number
#     res = 0
#     while num > 0:
#         rem = num % 10
#         res = res * 10 + rem
#         num = num // 10
    
#     if res == number:
#         return True
#     else:
#         return False


# # main program
# n = int(input("enter a number: "))
# if is_palindrome(n):
#     print("it is a palindrome")
# else:
#     print("it is not a palindrome")


# def divide(lo,hi,arr):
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

# weight=int(input())
# if weight%2==0 and weight!=2:
#     print("YES")
# else:
#     print("NO")

# n=int(input())
# for i in range(n):
#     a,b,c=map(int,input().split())
#     if c==a+b

# n=int(input())
# arr=list(map(int,input().split()))
# moves=0
# for i in range(1,n):
#      if arr[i]<arr[i-1]:
#        moves=moves+arr[i-1]-arr[i]
#        arr[i]=arr[i-1]
# print(moves)


# x1,v1,x2,v2=map(int,input().split())
# if v1>v2 and (x2-x1)%(v1-v2)==0:
#     print("YES")
# else:
#     print("NO")

# MOD = 10**9 + 7

# n = int(input())
# for _ in range(n):
#     a, b = map(int, input().split())
#     print(pow(a, b, MOD))



# s = input().lower()

# alpha = set()

# for ch in s:
#     if ch.isalpha():
#         alpha.add(ch)

# if len(alpha) == 26:
#     print("pangram")
# else:
#     print("not pangram")


# t = int(input())
# for _ in range(t):
#     y, x = map(int, input().split())
#     n = max(x, y)

#     if n % 2 == 0:   # even n → falls on y first
#         if y == n:
#             print(n*n - (x - 1))
#         else:
#             print((n-1)*(n-1) + y)
#     else:            # odd n → falls on x first
#         if x == n:
#             print(n*n - (y - 1))
#         else:
#             print((n-1)*(n-1) + x)

# n, x = map(int, input().split())
# arr = list(map(int, input().split()))

# vp = [(arr[i], i+1) for i in range(n)]
# vp.sort()

# for i in range(n):
#     a = vp[i][0]
#     left = i + 1
#     right = n - 1
#     target = x - a

#     while left < right:        # FIXED CONDITION
#         s = vp[left][0] + vp[right][0]

#         if s == target:
#             print(vp[i][1], vp[left][1], vp[right][1])
#             exit()
#         elif s < target:
#             left += 1
#         else:
#             right -= 1

# print("IMPOSSIBLE")

# def runningTime(arr):
#     def merge_sort(a):
#         if len(a) <= 1:
#             return a, 0
        
#         mid = len(a) // 2
#         left, inv_left = merge_sort(a[:mid])
#         right, inv_right = merge_sort(a[mid:])
        
#         merged = []
#         i = j = inv_split = 0
        
#         while i < len(left) and j < len(right):
#             if left[i] <= right[j]:
#                 merged.append(left[i])
#                 i += 1
#             else:
#                 merged.append(right[j])
#                 j += 1
#                 inv_split += len(left) - i   # **THIS counts the shifts**
        
#         merged.extend(left[i:])
#         merged.extend(right[j:])
        
#         return merged, inv_left + inv_right + inv_split
    
#     _, inversions = merge_sort(arr)
#     return inversions


# # input-output wrapper
# n = int(input())
# arr = list(map(int, input().split()))
# print(runningTime(arr))


# def missingNumbers(arr, brr):
#     from collections import Counter
    
#     ca = Counter(arr)
#     cb = Counter(brr)
    
#     missing = []
    
#     for num in cb:
#         if cb[num] > ca[num]:
#             missing.append(num)
    
#     return sorted(missing)
# n = int(input())
# arr = list(map(int, input().split()))
# m = int(input())
# brr = list(map(int, input().split()))

# result = missingNumbers(arr, brr)
# print(*result)

# def rotateLeft(d, arr):
#     d = d % len(arr)     # handle large rotations
#     return arr[d:] + arr[:d]
# n, d = map(int, input().split())
# arr = list(map(int, input().split()))

# res = rotateLeft(d, arr)
# print(*res)

# def twoStrings(s1, s2):
#     set1 = set(s1)
#     set2 = set(s2)

#     if set1 & set2:
#         return "YES"
#     return "NO"
# t = int(input())
# for _ in range(t):
#     s1 = input().strip()
#     s2 = input().strip()
#     print(twoStrings(s1, s2))


# import sys
# input = sys.stdin.readline

# n, q = map(int, input().split())
# arr = list(map(int, input().split()))
# px = [0] * (n + 1)
# for i in range(1, n + 1):
#     px[i] = px[i - 1] ^ arr[i - 1]
# for _ in range(q):
#     a, b = map(int, input().split())
#     print(px[b] ^ px[a - 1])


# class Solution:
#     def removeDuplicates(self, nums: List[int]) -> int:
#         if len(nums) == 0:
#             return 0

#         k = 1

#         for i in range(1, len(nums)):
#             if nums[i] != nums[i - 1]:
#                 nums[k] = nums[i]
#                 k += 1

#         return k


# class Solution:
#     def diagonalSum(self, mat: List[List[int]]) -> int:
        # n = len(mat)
        # total = 0

        # for i in range(n):
            
        #     total += mat[i][i]

            
        #     if i != n - 1 - i:   
        #         total += mat[i][n - 1 - i]

        # return total

# MOD = 10**9 + 7
# n = int(input())
# print(pow(2, n, MOD))

# n = int(input())
# movies = []
# for _ in range(n):
#     a, b = map(int, input().split())
#     movies.append((a, b))
# movies.sort(key=lambda x: x[1])

# count = 0
# last_end = 0

# for start, end in movies:
#     if start >= last_end:
#         count += 1
#         last_end = end

# print(count)
   
MAXA = 10**6

n = int(input())
arr = list(map(int, input().split()))

cnt = [0] * (MAXA + 1)


for x in arr:
    cnt[x] += 1


for g in range(MAXA, 0, -1):
    multiples = 0
    for k in range(g, MAXA + 1, g):
        multiples += cnt[k]
        if multiples >= 2:
            print(g)
            exit()

MOD = 10**9 + 7
n = int(input())
res = 0
d = 1
while d <= n:
    k = n // d
    last = n // k  
    cnt = last - d + 1
    sum_d = (d + last) * cnt // 2
    sum_d %= MOD
    res = (res + k * (sum_d % MOD)) % MOD
    d = last + 1
print(res % MOD)

n, x = map(int, input().split())
a = list(map(int, input().split()))
pairs = {}

for i in range(n):
    for j in range(i + 1, n):
        s = a[i] + a[j]
        need = x - s

        if need in pairs:
            for (p, q) in pairs[need]:
                if p != i and p != j and q != i and q != j:
                    print(p + 1, q + 1, i + 1, j + 1)
                    exit()
        if s not in pairs:
            pairs[s] = []
        pairs[s].append((i, j))

print("IMPOSSIBLE")

n = int(input())
a = list(map(int, input().split()))

stack = []
ans = [0] * n

for i in range(n):
    while stack and a[stack[-1]] >= a[i]:
        stack.pop()

    if stack:
        ans[i] = stack[-1] + 1   
    else:
        ans[i] = 0
        stack.append(i)
print(*ans)


import sys
input = sys.stdin.readline

n, a, b = map(int, input().split())
arr = list(map(int, input().split()))
p = [0] * (n + 1)
for i in range(1, n + 1):
    p[i] = p[i - 1] + arr[i - 1]

from collections import deque
dq = deque()
ans = -10**30

for r in range(1, n + 1):
    if r - a >= 0:
        idx = r - a
        while dq and p[dq[-1]] >= p[idx]:
            dq.pop()
        dq.append(idx)
    while dq and dq[0] < r - b:
        dq.popleft()
    if dq:
        ans = max(ans, p[r] - p[dq[0]])

print(ans)


n = int(input())

dp = [10**9] * (n + 1)
dp[0] = 0

for x in range(1, n + 1):
    for d in str(x):
        dp[x] = min(dp[x], 1 + dp[x - int(d)])

print(dp[n])


import sys
input = sys.stdin.readline
n, q = map(int, input().split())
arr = list(map(int, input().split()))
p = [0] * (n + 1)
for i in range(1, n + 1):
    p[i] = p[i - 1] + arr[i - 1]
for _ in range(q):
    a, b = map(int, input().split())
    print(p[b] - p[a - 1])
    
import sys
input = sys.stdin.readline
def modpow(a, d, mod):
    r = 1
    while d:
        if d & 1:
            r = r * a % mod
        a = a * a % mod
        d >>= 1
    return r
def is_prime(n):
    if n < 2:
        return False
    small_primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
    for p in small_primes:
        if n == p:
            return True
        if n % p == 0:
            return False

    d = n - 1
    s = 0
    while d % 2 == 0:
        d //= 2
        s += 1

    for a in [2, 325, 9375, 28178, 450775, 9780504, 1795265022]:
        if a % n == 0:
            continue
        x = modpow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def next_prime(n):
    x = n + 1
    while not is_prime(x):
        x += 1
    return x


t = int(input())
for _ in range(t):
    n = int(input())
    print(next_prime(n))


