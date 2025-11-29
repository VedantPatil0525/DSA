# Measuring time complexity using for loop
import time

start = time.time()
for i in range(1, 101):
  print(i)

print(time.time() - start)

# 1st Measured time - 0.00931406021118164

# Measuring time complexity using while loop
start = time.time()
i = 1
while i<= 100:
  print(i)
  i+=1

print(time.time() - start)

# 1st Measured time - 0.009786844253540039