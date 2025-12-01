# n = 1000
# k = 0

# for i in range(n//2, n+1):
#   for j in range(2, n+1, 2):
#     k = k + n//2

# print(k)

# if taken n=10, k will be 150 (practiced with this)
# if taken n=1000, k will be 125250000

# -------------------------------------------------

# L = [1, 2, 3, 4, 5]

# for i in range(0, len(L)):
#   for j in range(i+1, len(L)):
#     print('({},{})'.format(L[i], L[j]))

# Output: (1,2), (1,3), (1,4), (1,5), (2,3), (2,4), (2,5), (3,4), (3,5), (4,5)
# Time Complexity: O(n^2

# -------------------------------------------------

# A = [1, 2, 3, 4]
# B = [2, 3, 4, 5, 6]

# for i in A:
#   for j in B:
#     if i<j:
#       print('({}, {})'.format(i, j))

# Output: (1,2), (1,3), (1,4), (1,5), (1,6), (2,3), (2,4), (2,5), (2,6), (3,4), (3,5), (3,6), (4,5), (4,6)
# Time Complexity: O(n^2) or O(ab) where a and b are lengths of A and B respectively

# -------------------------------------------------

# def factorial(n):

#   if n==1:
#     return 1
#   else:
#     return n*factorial(n-1)
  
# print(factorial(5))

# Output: 120
# Time Complexity: O(n)

# -------------------------------------------------

def fib(n):

  if n==1 or n==0:
    return 1
  else:
    return fib(n-1) + fib(n-2)
  
print(fib(5))

# Output: 8
# Time Complexity: O(2^n) (i.e., exponential time complexity)

# -------------------------------------------------