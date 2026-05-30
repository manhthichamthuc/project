# Bài 25 – In các số từ a đến b theo bước nhảy k
# Input:
# 1 10 3
# Output:
# 1
# 4
# 7
# 10


# a = int(input())
# b = int(input())
# k = int(input())

# for i in range(a, b + 1, k):
#     print(i)


# Bài 27 – In các số hoàn hảo ≤ n
# Input:
# 28
# Output:
# 6 28  
# If n % i==0: 
# 	Tong = tong + i 
# If tong==n: 
# 	print(“là số hoàn hảo 
# 6: 1 + 2 + 3 = 6 => 6 là số hoàn hảo 
# Công thức: Tổng các ước số bằng chính số đó


# n = int(input())
# for num in range(1, n + 1):
#     tong = 0
#     for i in range(1, num):
#         if num % i == 0:
#             tong += i
#     if tong == num:
#         print(num, end=" ")



# Bài 28 – In các số Fibonacci ≤ n
# Input:
# 10
# Output:
# 0 1 1 2 3 5 8


# n = int(input())

# a, b = 0, 1
# for i in range(n + 1):  # số vòng lặp đủ lớn
#     if a > n:
#         break
#     print(a, end=" ")
#     a, b = b, a + b



# Bài 29 – In các số chia hết cho 3 nhưng không chia hết cho 2 ≤ n
# Input:
# 10
# Output:
# 3 9

# n = int(input())

# for i in range(1, n + 1):
#     if i % 3 == 0 and i % 2 != 0:
#         print(i, end=" ")



# Bài 30 – Đếm số số lẻ ≤ n
# Input:
# 10
# Output:
# 5
# Công thức: 1,3,5,7,9 → 5 số


# n = int(input())
# dem = 0

# for i in range(1, n + 1):
#     if i % 2 != 0:
#         dem += 1

# print(dem)


# C. Bài tập nâng cao hơn (31–40)
# Bài 31 – In bảng cửu chương từ 1–5
# Output:
# 1x1=1
# ...
# 5x10=50


# for i in range(1, 6):
#     for j in range(1, 11):
#         print(f"{i}x{j}={i*j}")


# Bài 32 – In các số chia hết cho 2 và 3 ≤ n
# Input:
# 12
# Output:
# 6 12


# n = int(input())

# for i in range(1, n + 1):
#     if i % 2 == 0 and i % 3 == 0:
#         print(i, end=" ")


# Bài 33 – Tính tổng các số chính phương ≤ n
# Input:
# 10
# Output:
# 14
# Công thức: 1+4+9=14

# n = int(input())
# tong = 0

# for i in range(1, n + 1):
#     if i * i <= n:
#         tong += i * i

# print(tong)



# Bài 34 – In các số lẻ từ n về 1
# Input:
# 10
# Output:
# 9 7 5 3 1


# n = int(input())

# for i in range(n, 0, -1):
#     if i % 2 != 0:
#         print(i, end=" ")
        
        
# Bài 35 – Tính tổng các số từ n về 1
# Input:
# 5
# Output:
# 15
# Công thức: 5+4+3+2+1=15

# m = int(input())
# tong = 0
# for i in range(m, 0, -1):
#     tong += i
    
# print(tong)


# Bài 36 – Tính tích các số từ n về 1
# Input:
# 5
# Output:
# 120
# Công thức: 5×4×3×2×1=120

# n = int(input())
# tich = 1
# for i in range (n, 0, -1):
#     tich*=i
    
# print (tich)


# Bài 37 – In các số chia hết cho 4 ≤ n
# Input:
# 20
# Output:
# 4 8 12 16 20


# n = int(input())
# for i in range(1, n + 1):
#     if i % 4 == 0:
#         print(i, end=" ")

# Bài 38 – In các số không chia hết cho 2 ≤ n
# Input:
# 10
# Output:
# 1 3 5 7 9

# n = int(input())

# for i in range(1, n + 1):
#     if i % 2 != 0:
#         print(i, end=" ")

# Bài 39 – Tính tổng các số chia hết cho 5 ≤ n
# Input:
# 15
# Output:
# 30
# Công thức: 5+10+15=30


# n = int(input())
# tong = 0
# for i in range(1, n + 1):
#     if i % 5 == 0:
#         tong += i
# print(tong)

# Bài 40 – In các số từ a đến b theo bước nhảy âm
# Input:
# 10 2 -2
# Output:
# 10 8 6 4 2


# a = int(input())
# b = int(input())
# m = int(input())
# for i in range(a, b-1, m):
#     print(i, end=" ")