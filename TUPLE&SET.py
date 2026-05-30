# Bài 1 – Tạo tuple
# Input: Không
# Output:
# (1,2,3,4,5)

# tuple=(1,2,3,4,5)
# print(tuple)

# Bài 2 – Truy cập phần tử
# Input: (10,20,30)
# Output:
# 10
# 30

# tuple=(10,20,30)
# print(tuple[0])
# print(tuple[2])

# Bài 3 – Slicing tuple
# Input: (1,2,3,4,5)
# Output:
# (2,3,4)

# tuple=(1,2,3,4,5)
# print(tuple[1:4])

# Bài 4 – Độ dài tuple
# Input: (1,2,3)
# Output:
# 3

# tuple=(1,2,3)
# print(len(tuple))

# Bài 5 – Tìm max tuple
# Input: (3,5,2)
# Output:
# 5

# n=(3, 5, 2)
# print(max(n))

# Bài 6 – Tìm min tuple
# Input: (3,5,2)
# Output:
# 2

# n=(3, 5, 2)
# print(min(n))

# Bài 7 – Tổng tuple
# Input: (1,2,3)
# Output:
# 6

# n=(1,2,3)
# print(sum(n))

# Bài 8 – Đếm số lần xuất hiện
# Input: (1,2,1,3,1)
# Output:
# 3

# n=(1,2,1,3,1)
# (1, 2, 1, 3, 1).count(1)
# print(n.count(1))

# Bài 9 – Vị trí xuất hiện
# Input: (5,2,9,1), tìm 9
# Output:
# 2

# n=(5,2,9,1)
# (5, 2, 9, 1).index(9)
# print(n.index(9))

# Bài 10 – Tạo set
# Input: [1,2,2,3]
# Output:
# {1,2,3}

# n={1, 2, 3, 3, 2}
# print(n)

# Bài 11 – Thêm phần tử vào set
# Input: {1,2,3}, thêm 4
# Output:
# {1,2,3,4}

# n=set(map(int, input().split()))
# n.add(4)
# print(n)

# Bài 12 – Xóa phần tử khỏi set
# Input: {1,2,3}, xóa 2
# Output:
# {1,3}

# n=set(map(int,input().split()))
# n.remove(2)
# print(n)

# Bài 13 – Xóa phần tử không có
# Input: {1,2,3}, discard 5
# Output:
# {1,2,3}

# n=set(map(int,input().split()))
# n.discard(5)
# print(n)

# Bài 14 – Hợp hai set
# Input: {1,2} | {2,3}
# Output:
# {1,2,3}

# n=set(map(int, input().split()))
# m=set(map(int, input().split()))
# p=m|n
# print(p)

# Bài 15 – Giao hai set
# Input: {1,2} & {2,3}
# Output:
# {2}

# n=set(map(int, input().split()))
# m=set(map(int, input().split()))
# k=n&m
# print(k)

# Bài 16 – Hiệu hai set
# Input: {1,2,3} - {2,3}
# Output:
# {1}

# n=set(map(int, input().split()))
# m=set(map(int, input().split()))
# hieu=n-m
# print(hieu)

# Bài 17 – Hiệu đối xứng
# Input: {1,2} ^ {2,3}
# Output:
# {1,3}
# n=set(map(int, input().split()))
# m=set(map(int, input().split()))
# h=n^m
# print(h)

# Bài 18 – Kiểm tra phần tử có trong set
# Input: {1,2,3}, 2
# Output:
# True

# n=set(map(int, input().split()))
# m=int(input("nhập phần tử cần kiểm tra: "))
# if m in n:
#     print("True")
# else:
#     print("False")

# Bài 19 – Kiểm tra phần tử không có
# Input: {1,2,3}, 5
# Output:
# False

# n=set(map(int, input().split()))
# m=int(input("nhập phần tử cần kiểm tra: "))
# if m not in n:
#     print("False")
# else:
#     print("True")

# Bài 20 – Chuyển tuple thành list
# Input: (1,2,3)
# Output:
# [1,2,3]

# t = (1,2,3)
# lst = list(t)
# print(lst)

# Bài 21 – Chuyển list thành tuple
# Input: [1,2,3]
# Output:
# (1,2,3)

# lst = [1,2,3]
# t = tuple(lst)
# print(t)

# Bài 22 – Chuyển list thành set
# Input: [1,2,2,3]
# Output:
# {1,2,3}

# lst = [1,2,2,3]
# s = set(lst)
# print(s)

# Bài 23 – Chuyển set thành list
# Input: {1,2,3}
# Output:
# [1,2,3]

# s= {1,2,3}
# lst = list(s)
# print(lst)

# Bài 24 – Đếm phần tử tuple > x
# Input: (1,5,3,7), x=4
# Output:
# 2
# n=tuple(map(int, input("Nhập vào tuple: ").split()))
# x=int(input("Nhập giá trị x: "))
# dem=0
# for i in n:
#     if i>x:
#         dem+=1
# print(dem)

# Bài 25 – Đếm phần tử set > x
# Input: {1,5,3,7}, x=4
# Output:
# 2

# n=set(map(int, input("Nhập vào set: ").split()))
# x=int(input("Nhập giá trị x: "))
# dem=0
# for i in n:
#     if i>x:
#         dem+=1
# print(dem)

# Bài 26 – Tìm phần tử lớn nhất tuple
# Input: (3,5,7,2)
# Output:
# 7

# n=tuple(map(int, input("Nhập vào tuple: ").split()))
# print(max(n))

# Bài 27 – Tìm phần tử nhỏ nhất set
# Input: {3,5,7,2}
# Output:
# 2

# n=set(map(int,input("nhập vào set: ").split()))
# print(min(n))

# Bài 28 – Xóa tất cả phần tử set
# Input: {1,2,3}
# Output:
# set()

# n=set(map(int,input("Nhập vào set: ").split()))
# n.clear()
# print(n)

# Bài 29 – Tạo tuple rỗng
# Input: Không
# Output:
# ()

# tuple=()

# Bài 30 – Tạo set rỗng
# Input: Không
# Output:
# set()

# set=()

# Bài 31 – Kiểm tra tuple rỗng
# Input: ()
# Output:
# True

# t=()
# print(len(t)==0)

# Bài 32 – Kiểm tra set rỗng
# Input: set()
# Output:
# True

# s=set()
# print(len(s)==0)

# Bài 33 – Tuple lồng nhau
# Input: ((1,2),(3,4))
# Output:
# (1,2),(3,4)

# t=((1,2),(3,4))
# for x in t:
#     print(x, end = " ")

# Bài 34 – Set từ tuple
# Input: (1,2,2,3)
# Output:
# {1,2,3}

# t=(1,2,2,3)
# s=set(t)
# print(s)

# Bài 35 – Tuple từ set
# Input: {1,2,3}
# Output:
# (1,2,3)

# Bài 36 – Kiểm tra phần tử trong tuple
# Input: (1,2,3), 2
# Output:
# True

# Bài 37 – Kiểm tra phần tử không trong tuple
# Input: (1,2,3), 5
# Output:
# False

# Bài 38 – Tạo tuple từ input
# Input: 1 2 3 4
# Output:
# (1,2,3,4)

# Bài 39 – Tạo set từ input
# Input: 1 2 2 3 4
# Output:
# {1,2,3,4}

# Bài 40 – Tạo tuple lồng tuple
# Input: (1,2),(3,4)
# Output:
# ((1,2),(3,4))

