# Bài 1 – Tạo list
# Input: Không
# Output:
# [1,2,3,4,5]

# n=list(map(int,input("Nhập vào danh sách: ").split()))
# print(n)


# Bài 2 – Truy cập phần tử
# Input: [10,20,30,40]
# Output:
# 10  # phần tử đầu tiên
# 40  # phần tử cuối


# n=list(map(int,input("Nhập vào danh sách: ").split()))
# print(n[0])
# print(n[4])



# Bài 3 – Cắt list
# Input: [1,2,3,4,5]
# Output:
# [2,3,4]

# n=list(map(int,input("Nhập vào danh sách: ").split()))
# print(n[1:4])


# Bài 4 – Thêm phần tử cuối
# Input: [1,2,3], thêm 4
# Output:
# [1,2,3,4]

# n=list(map(int,input("Nhập vào danh sách: ").split()))
# a=int(input("Nhập phần tử cần thêm: "))
# n.append(a)
# print(n)


# Bài 5 – Thêm phần tử vào vị trí 2
# Input: [1,2,3], thêm 10 vào index 2
# Output:
# [1,2,10,3]

# n=list(map(int,input("Nhập vào danh sách: ").split()))
# a=int(input("Nhập phần tử cần thêm: "))
# n.insert(2,a)
# print(n)


# Bài 6 – Nối list
# Input: [1,2] + [3,4]
# Output:
# [1,2,3,4]

# n=list(map(int,input("Nhập vào danh sách 1: ").split()))
# m=list(map(int,input("Nhập vào danh sách 2: ").split()))
# print(n+m)


# Bài 7 – Lặp list
# Input: [1,2]*3
# Output:
# [1,2,1,2,1,2]

# n=list(map(int,input("Nhập vào danh sách: ").split()))
# print(n*7)


# Bài 8 – Xóa phần tử giá trị 2
# Input: [1,2,3,2]
# Output:
# [1,3,2]


# n=list(map(int,input("Nhập vào danh sách: ").split()))
# n.remove(2)
# print(n)


# Bài 9 – Xóa phần tử index 1
# Input: [10,20,30]
# Output:
# [10,30]


# n=list(map(int,input("Nhập vào danh sách: ").split()))
# del n[3]
# print(n)


# Bài 10 – Pop phần tử cuối
# Input: [1,2,3]
# Output:
# [1,2]


# n=list(map(int,input("Nhập vào danh sách: ").split()))
# n.pop()
# print(n)


# Bài 11 – Xóa tất cả
# Input: [1,2,3]
# Output:
# []


# n=list(map(int,input("Nhập vào danh sách: ").split()))
# n.clear()
# print(n)


# Bài 12 – Duyệt list
# Input: [1,2,3]
# Output:
# 1
# 2
# 3


# n=list(map(int,input("Nhập vào danh sách: ").split()))
# for i in n:
#     print(i)


# Bài 13 – Đếm độ dài list
# Input: [1,2,3,4]
# Output:
# 4

# n=list(map(int,input("Nhập vào danh sách: ").split()))
# len([n])
# print(len(n))

# Bài 14 – Tìm max
# Input: [5,2,9,1]
# Output:
# 9


# n=list(map(int,input("Nhập vào danh sách: ").split()))
# max([n])
# print(max(n))


# Bài 15 – Tìm min
# Input: [5,2,9,1]
# Output:
# 1


# n=list(map(int,input("Nhập vào danh sách: ").split()))
# min([n])
# print(min(n))


# Bài 16 – Tính tổng
# Input: [1,2,3,4]
# Output:
# 10

# n=list(map(int,input("Nhập vào danh sách: ").split()))
# tong=sum(n)
# print(tong)

# Bài 17 – Đếm số lần xuất hiện
# Input: [1,2,1,3,1]
# Output:
# 3

# n=list(map(int,input("Nhập vào danh sách: ").split()))
# x=int(input("Nhập phần tử cần đếm: "))
# print(n.count(x))

# Bài 18 – Vị trí xuất hiện đầu tiên
# Input: [5,2,9,1], tìm 9
# Output:
# 2

# n=list(map(int,input("Nhập vào danh sách: ").split()))
# x=int(input("Nhập phần tử cần tìm: "))
# print(n.index(x))

# Bài 19 – Sắp xếp tăng dần
# Input: [4,1,3,2]
# Output:
# [1,2,3,4]

# n=list(map(int,input("Nhập vào danh sách: ").split()))
# n.sort()
# print(n)

# Bài 20 – Đảo ngược list
# Input: [1,2,3]
# Output:
# [3,2,1]

# n=list(map(int,input("Nhập vào danh sách: ").split()))
# n.reverse()
# print(n)

# Bài 21 – List lồng nhau
# Input: [[1,2],[3,4]]
# Output:
# 1 2
# 3 4

# n=list(eval(input("Nhập vào danh sách: ")))
# for i in n:
#     for j in i:
#         print(j, end=" ")
#     print()

# Bài 22 – Tổng các phần tử trong list
# Input: [1,2,3,4,5]
# Output:
# 15

# n=list(map(int,input("Nhập vào danh sách: ").split()))
# tong=sum(n)
# print(tong)

# Bài 23 – Trung bình các phần tử
# Input: [2,4,6]
# Output:
# 4.0
# Công thức: TB = sum(list)/len(list)

# n=list(map(int,input("Nhập vào danh sách: ").split()))
# tong=sum(n)
# print(tong/len(n))

# Bài 24 – Thêm nhiều phần tử bằng extend
# Input: [1,2], [3,4]
# Output:
# [1,2,3,4]

# n=list(map(int,input("Nhập vào danh sách: ").split()))
# m=list(map(int,input("Nhập vào danh sách: ").split()))
# n.extend(m)
# print(n)

# Bài 25 – Kiểm tra phần tử có trong list
# Input: [1,2,3], 2
# Output:
# True

# n=list(map(int,input("Nhập vào danh sách: ").split()))
# x=int(input("Nhập phần tử cần tìm: "))
# print(x in n)

# Bài 26 – Tìm phần tử lớn thứ 2
# Input: [5,9,2,7]
# Output:
# 7

# n=list(map(int,input("Nhập vào danh sách: ").split()))
# n.sort()
# print(n[-2])

# Bài 27 – Tìm phần tử nhỏ thứ 2
# Input: [5,9,2,7]
# Output:
# 5

# n=list(map(int,input("Nhập vào danh sách: ").split()))
# n.sort()
# print(n[1])

# Bài 28 – Tổng phần tử chẵn
# Input: [1,2,3,4,5,6]
# Output:
# 12

# n=list(map(int,input("Nhập vào danh sách: ").split()))
# tong=0
# for i in n:
#     if i%2==0:
#         tong+=i
# print(tong)

# Bài 29 – Tổng phần tử lẻ
# Input: [1,2,3,4,5]
# Output:
# 9

# n=list(map(int,input("Nhập vào danh sách: ").split()))
# tong=0
# for i in n:
#     if i%2!=0:
#         tong+=i
# print(tong)

# Bài 30 – Tạo list từ 1 đến n
# Input: 5
# Output:
# [1,2,3,4,5]

# n=int(input())
# a=[]
# for i in range(1,n+1):
#     a.append(i)
# print(a)

# Bài 31 – Nhân đôi các phần tử
# Input: [1,2,3]
# Output:
# [2,4,6]

# n=list(map(int,input("Nhập vào danh sách: ").split()))
# for i in range(len(n)):
#     n[i]*=2
# print(n)

# Bài 32 – Bình phương các phần tử
# Input: [1,2,3]
# Output:
# [1,4,9]

# n=list(map(int,input("Nhập vào danh sách: ").split()))
# for i in range(len(n)):
#     n[i]**=2
# print(n)

# Bài 33 – Kiểm tra list rỗng
# Input: []
# Output:
# True

# n=list(map(int,input("Nhập vào danh sách: ").split()))
# print(len(n)==0)

# Bài 34 – Đếm số phần tử > x
# Input: [1,5,3,7], x=3
# Output:
# 2

# n=list(map(int,input("Nhập vào danh sách: ").split()))
# x=int(input("Nhập giá trị x: "))
# dem=0
# for i in n:
#     if i>x:
#         dem+=1
# print(dem)

# Bài 35 – Xóa tất cả phần tử lớn hơn x
# Input: [1,5,3,7], x=4
# Output:
# [1,3]

# n=list(map(int,input("Nhập vào danh sách: ").split()))
# x=int(input("Nhập giá trị x: "))
# n=[i for i in n if i<=x]
# print(n)

# Bài 36 – List các số lẻ
# Input: [1,2,3,4,5]
# Output:
# [1,3,5]

# n=list(map(int,input("Nhập vào danh sách: ").split()))
# le=[]
# for i in n:
#     if i%2!=0:
#         le.append(i)
# print(le)

# Bài 37 – List các số chẵn
# Input: [1,2,3,4,5]
# Output:
# [2,4]

# n=list(map(int,input("Nhập vào danh sách: ").split()))
# chan=[]
# for i in n:
#     if i%2==0:
#         chan.append(i)
# print(chan)

# Bài 38 – Tổng lập phương các phần tử
# Input: [1,2,3]
# Output:
# 36
# Công thức: sum([x**3 for x in list])

# n=list(map(int,input("Nhập vào danh sách: ").split()))
# print(sum([x**3 for x in n]))

# Bài 39 – Tìm phần tử xuất hiện nhiều nhất
# Input: [1,2,2,3,2,4]
# Output:
# 2

# n=list(map(int,input("Nhập vào danh sách: ").split()))
# max_count=0
# for i in n:
#     if n.count(i)>max_count:
#         max_count=n.count(i)
#         phan_tu=i
# print(phan_tu)

# Bài 40 – Xóa trùng lặp trong list
# Input: [1,2,2,3,1]
# Output:
# [1,2,3]

# n=list(map(int,input("Nhập vào danh sách: ").split()))
# kq=[]
# for i in n:
#     if i not in kq:
#         kq.append(i)
# print(kq)