# Bài 1 – In các số từ 1 đến n
# Input:
# 5
# Output:
# 1
# 2
# 3
# 4
# 5

# n= int(input())
# i = 1
# while i <= n:
#     print(i)
#     i += 1
    
    
# Bài 2 – In các số từ n về 1
# Input:
# 5
# Output:
# 5
# 4
# 3
# 2
# 1


# n= int(input())
# while n >= 1:
#     print(n)
#     n -= 1


# Bài 3 – In các số chẵn từ 1 đến n
# Input:
# 10
# Output:
# 2
# 4
# 6
# 8
# 10


# n= int(input())
# i=2
# while i<=n:
#     print(i)
#     i += 2


# Bài 4 – In các số lẻ từ 1 đến n
# Input:
# 10
# Output:
# 1
# 3
# 5
# 7
# 9

# n= int(input())
# i=1
# while i<= n:
#     print(i)
#     i += 2


# Bài 5 – Tính tổng các số từ 1 đến n
# Input:
# 5
# Output:
# 15


# n = int(input())
# i = 1
# tong = 0
# while i <= n:
#     tong += i
#     i += 1
# print(tong) 


# Bài 6 – Tính tích các số từ 1 đến n
# Input:
# 5
# Output:
# 120

# n= int(input())
# i=1
# tich=1
# while i <= n:
#     tich*=i
#     i += 1
# print(tich)


# Bài 7 – Đếm số chia hết cho 3 từ 1 đến n
# Input:
# 10
# Output:
# 3


# n = int(input())
# i=1
# dem=0
# while i <= n:
#     if i % 3 == 0:
#         dem += 1
#     i += 1
# print(dem)


# Bài 8 – Tính tổng các số chẵn từ 1 đến n
# Input:
# 10
# Output:
# 30


# n = int(input())
# i = 2
# tong = 0
# while i <= n:
#     tong += i
#     i += 2
# print(tong)


# Bài 9 – Tính tổng các số lẻ từ 1 đến n
# Input:
# 10
# Output:
# 25


# n=int(input())
# i=1
# tong=0
# while i<=n:
#     tong+=i
#     i+=2
# print(tong)


# Bài 10 – In các số Fibonacci ≤ n
# Input:
# 10
# Output:
# 0 1 1 2 3 5 8


# n = int(input())
# a, b = 0, 1
# while a <= n:
#     print(a, end=" ")
#     a, b = b, a + b
    


# Bài 11 – Kiểm tra số nguyên tố ≤ n
# Input:
# 10
# Output:
# 2 3 5 7





# Bài 12 – Tìm số lớn nhất ≤ n chia hết cho 3
# Input:
# 20
# Output:
# 18


# n = int(input())
# while n>=0:
#     if n%3 == 0:
#         print(n)
#         break
#     n-=1


# Bài 13 – In các số từ a đến b
# Input:
# 3 7
# Output:
# 3
# 4
# 5
# 6
# 7

# a = int(input())
# b = int(input())
# while a<=b:
#     print(a)
#     a += 1
    

# Bài 14 – Tính tổng các số từ a đến b
# Input:
# 3 7
# Output:
# 25


# a= int(input())
# b= int(input())
# tong=0
# while a<=b:
#     tong+=a
#     a += 1
# print(tong)


# Bài 15 – Tính tích các số từ a đến b
# Input:
# 2 4
# Output:
# 24


# a= int(input())
# b= int(input())
# tich=1
# while a<=b:
#     tich*=a
#     a += 1
# print(tich)



# Bài 16 – In các số từ n về 1 theo bước nhảy k
# Input:
# 10 2
# Output:
# 10
# 8
# 6
# 4
# 2

# n=int(input())
# k=int(input())
# while n>=1:
#     print(n)
#     n-=k


# Bài 17 – Tính tổng các chữ số của n
# Input:
# 1234
# Output:
# 10

# n=int(input())
# tong=0
# while n>0:
#     tong += n%10
#     n//=10
# print(tong)


# Bài 18 – Đếm số số chia hết cho 2 ≤ n
# Input:
# 10
# Output:
# 5


# n=int(input())
# dem=0
# while n>=1:
#     if n%2==0:
#         dem+=1
#     n-=1
# print(dem)


# Bài 19 – Đếm số số lẻ ≤ n
# Input:
# 10
# Output:
# 5


# n=int(input())
# dem=0
# while n>=1:
#     if n%2!=0:
#         dem+=1
#     n-=1
# print(dem)



# Bài 20 – In các số chính phương ≤ n
# Input:
# 20
# Output:
# 1 4 9 16

# n=int(input())
# i=1
# while i*i<=n:
#     print (i*i, end=" ")
#     i+=1
# print(n)



# Bài 21 – In các số hoàn hảo ≤ n
# Input:
# 28
# Output:
# 6 28

# n=int(input())
# i=1
# while i<=n:
#     tong=0
#     j=1
#     while j<i:
#         if i%j==0:
#             tong+=j
#         j+=1
#     if tong==i:
#         print(i, end=" ")
#     i+=1



# Bài 22 – Tính tổng các số chia hết cho 5 ≤ n
# Input:
# 15
# Output:
# 30


# n=int(input())
# tong=0
# i=1
# while i<=n:
#     if i%5==0:
#         tong+=i
#     i+=1
# print(tong)



# Bài 23 – Tính tích các số chia hết cho 3 ≤ n****************************************************************************************
# Input:
# 10
# Output:
# 18 


# n=int(input())
# tich=1
# i=1
# while i<=n:
#     if i%3==0:
#         tich*=i
# print(tich)



# Bài 24 – In các số từ n về 1
# Input:
# 5
# Output:
# 5 4 3 2 1



# n=int(input())
# while n>=1:
#     print(n, end=" ")
#     n-=1
# print(n)



# Bài 25 – In các số từ n về 1 lẻ
# Input:
# 10
# Output:
# 9 7 5 3 1


# n=int(input())
# while n>=1:
#     if n%2==1:
#         print(n, end=" ")
#     n-=1
# print(n)



# Bài 26 – In bảng cửu chương n
# Input:
# 3
# Output:
# 3 x 1 = 3
# 3 x 2 = 6
# ...
# 3 x 10 = 30



