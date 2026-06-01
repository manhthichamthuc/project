# Bài 1 – Hàm in chào
# Yêu cầu: Viết hàm chao() in ra "Chào các bạn!"
# Input: Không có
# Output:
# Chào các bạn!

# def chao():
#     print("Chào các bạn!")
# chao()



# Bài 2 – Hàm tính tổng 2 số
# Yêu cầu: Viết hàm tong(a, b) trả về tổng 2 số
# Input: a=5, b=7
# Output:
# 12


# a=int(input())
# b=int(input())
# def tong(a, b):
#     return a+b
# print(tong(a, b))



# Bài 3 – Hàm tính bình phương
# Yêu cầu: Viết hàm binh_phuong(x) trả về x²
# Input: x=4
# Output:
# 16
# Công thức: x² = x * x


# n=int(input())
# def binhphuong(x):
#     return x*x
# print(binhphuong(n))


# Bài 4 – Hàm tính diện tích hình chữ nhật
# Yêu cầu: dien_tich(a, b) trả về diện tích
# Input: a=5, b=3
# Output:
# 15
# Công thức: Diện tích = dài * rộng



# a=int(input())
# b=int(input())
# def dientich(a, b):
#     return a*b
# print(dientich(a, b))



# Bài 5 – Hàm tính chu vi hình chữ nhật
# Input: a=5, b=3
# Output:
# 16
# Công thức: Chu vi = 2*(a+b)


# a=int(input())
# b=int(input())
# def chu_vi(a, b):
#     return 2*(a+b)
# print(chu_vi(a, b))



# Bài 6 – Hàm kiểm tra số chẵn
# Input: x=4
# Output:
# True

# x=int(input())
# def kiem_tra_so_chan(x):
#     return x%2==0
# print(kiem_tra_so_chan(x))


# Bài 7 – Hàm kiểm tra số lẻ
# Input: x=5
# Output:
# True


# x=int(input())
# def kiem_tra_so_le(x):
#     return x%2!=0
# print(kiem_tra_so_le(x))


# Bài 8 – Hàm tính giai thừa
# Input: n=5
# Output:
# 120
# Công thức: n! = n * (n-1) * ... * 1

# n=int(input())
# def giaithau(n): 
#     gt = 1 
#     i = 1
#     while i<=n: 
#         gt*=i 
#         i+=1 
#     return gt 
# n = 5 
# print(giaithau(n))

# Bài 9 – Hàm tính Fibonacci thứ n
# Input: n=6
# Output:
# 8
# Công thức: F0=0, F1=1, Fn = F(n-1) + F(n-2)



# n=int(input())
# def fibonacci(n):
#     a, b = 0, 1
#     for _ in range(n):
#         a, b = b, a + b
#     return a
# print (fibonacci(n))



# Bài 10 – Hàm kiểm tra số nguyên tố
# Input: x=7
# Output:
# True

# x= int(input())
# def kiem_tra_so_nguyen_to(x):
#     if x < 2:
#         return False
#     for i in range(2, int(x**0.5) + 1):
#         if x % i == 0:
#             return False
#     return True
# print(kiem_tra_so_nguyen_to(x))

# Bài 11 – Hàm tính lương nhân viên
# Input: luong_cb=5000, thuong=0.1
# Output:
# 5500.0
# Công thức: Lương = lương cơ bản * (1 + thưởng)


# def tinh_luong(luongcb, thuong): 
#     luong = luongcb * (1+thuong) 
#     return luong 
# luongcb = int(input("Nhap luong co ban: ")) 
# thuong = float(input("Nhap luong thuong ")) 
# print(tinh_luong(luongcb, thuong))



# Bài 12 – Hàm tính trung bình 3 số
# Input: a=5, b=7, c=9
# Output:
# 7.0
# Công thức: TB = (a+b+c)/3


# a=int(input())
# b=int(input())
# c=int(input())
# def trungbinh3so(a, b, c):
#     return (a+b+c)/3
# print(trungbinh3so(a, b, c))


# Bài 13 – Hàm đổi độ C sang độ F
# Input: C=100
# Output:
# 212.0
# Công thức: F = C * 9/5 + 32

# c=int(input("nhập vào nhiệt độ C: "))
# def c_to_f(c):
#     return (c*9/5+32)
# print (c_to_f(c))



# Bài 14 – Hàm in tam giác sao
# Input: n=3
# Output:
# *
# **
# ***

# n=int(input())
# def tamgiacsao(n):
#     for i in range(1, n+1):
#         print('*'*i)
# print(tamgiacsao(n))



# Bài 15 – Hàm kiểm tra số âm, dương, 0
# Input: x=-2
# Output:
# Âm

# n=int(input())
# def kiemtraamduong(n):
#     if n<0:
#         return "Âm"
#     elif n>0:
#         return "Dương"
#     else:
#         return "0"
# print (kiemtraamduong(n))





# Bài 16 – Hàm tính tổng 1 list
# Input: [1,2,3,4,5]
# Output:
# 15







# Bài 17 – Hàm tìm max trong list
# Input: [5,2,9,1]
# Output:
# 9






# Bài 18 – Hàm tìm min trong list
# Input: [5,2,9,1]
# Output:
# 1





# Bài 19 – Hàm đảo ngược chuỗi
# Input: "Python"
# Output:
# nohtyP





# Bài 25 – Hàm in bảng cửu chương
# Input: n=3
# Output:
# 3 x 1 = 3
# 3 x 2 = 6
# 3 x 3 = 9
# ...


# n=int(input())
# def bangcuuchuong(n):
#     for i in range(0,11):
#         print(f"{n} x {i} = {n*i}")
# print(bangcuuchuong(n))


# Bài 32 – Hàm tính tổng dãy số từ 1 đến n
# Input: n=5
# Output:
# 15
# Công thức: S = n*(n+1)/2



# n=int(input())
# def hamtinhtong(n):
#     for i in range(1,n+1):
#         return n*(n+1)//2
# print(hamtinhtong(n))




# Bài 33 – Hàm tính tổng dãy số chẵn từ 1 đến n
# Input: n=6
# Output:
# 12


# n=int(input())
# def hamtinhtongchan(n):
#     tong=0
#     for i in range(1,n+1):
#         if i%2==0:
#             tong+=i
#     return tong
# print(hamtinhtongchan(n))



# Bài 34 – Hàm tính tổng dãy số lẻ từ 1 đến n
# Input: n=6
# Output:
# 9



# def tong_so_le(n): 
#     tong = 0 
#     i=1 
#     while i<=n: 
#         if i%2!=0: 
#             tong+=i 
#         i+=1 
#     return tong 
# n = 6 
# print(tong_so_le(n))





# Bài 40 – Hàm tính tổng lập phương từ 1 đến n
# Input: 3
# Output:
# 36
# Công thức: 1³ + 2³ + ... + n³

# def tong_lap_phuong(n):
#     tong = 0
#     for i in range(1, n+1):
#         tong += i ** 3
#     return tong

# n = 3
# print(tong_lap_phuong(n))


