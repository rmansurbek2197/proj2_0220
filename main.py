# 1
n = int(input())
mx = None
for i in range(n):
    x = int(input())
    if mx is None or x > mx:
        mx = x
print(mx)

# 2
n = int(input())
mn = None
for i in range(n):
    x = int(input())
    if mn is None or x < mn:
        mn = x
print(mn)

# 3
n = int(input())
even_sum = 0
odd_sum = 0
for i in range(n):
    x = int(input())
    if x % 2 == 0:
        even_sum += x
    else:
        odd_sum += x
print(even_sum)
print(odd_sum)

# 4
n = int(input())
cnt = 0
for i in range(n):
    x = int(input())
    if x > 0:
        cnt += 1
print(cnt)

# 5
n = int(input())
cnt = 0
for i in range(n):
    x = int(input())
    if x < 0:
        cnt += 1
print(cnt)
