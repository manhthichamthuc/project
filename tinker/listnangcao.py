# Bài 1 – Tạo list số từ 1 đến 10
# Input: Không
# Output:
# [1,2,3,4,5,6,7,8,9,10]

# lst = [i for i in range(1,11)]
# print(lst)


# Bài 2 – List số lẻ 1..20
# Input: Không
# Output:
# [1,3,5,7,9,11,13,15,17,19]

# lst = [i for i in range(1,21) if i%2!=0]
# print(lst)

# Bài 3 – Bình phương 1..5
# Input: Không
# Output:
# [1,4,9,16,25]

# lst = [1,2,3,4,5]
# squared = [x**2 for x in lst]
# print(squared)


# Bài 4 – Tạo list nhân đôi phần tử chẵn
# Input: [1,2,3,4,5]
# Output:
# [4,8]

# lst = [1,2,3,4,5]
# squared = [x*2 for x in lst if x%2==0]
# print(squared)

# Bài 5 – Tạo list chữ hoa từ list chuỗi
# Input: ["python","java","c"]
# Output:
# ['PYTHON','JAVA','C']

# lst = ["python","java","c"]
# uppercase = [x.upper() for x in lst]
# print(uppercase)

# Bài 6 – Copy list độc lập
# Input: [1,2,3]
# Output:
# [1,2,3]

# lst= [1,2,3]
# copy_lst = lst.copy()
# copy_lst.append(4)
# print(f"lst = {lst}, copy_lst = {copy_lst}")

# Bài 7 – Thêm phần tử vào copy
# Input: [1,2,3]
# Output:
# a = [1,2,3,4], b = [1,2,3]

# lst= [1,2,3]
# copy_lst = lst.copy()
# copy_lst.append(4)
# print(f"lst = {lst}, copy_lst = {copy_lst}")

# Bài 8 – Duyệt list với enumerate *******************************************************************************************************
# Input: [10,20,30]
# Output:
# Index 0: 10
# Index 1: 20
# Index 2: 30 



# Bài 9 – Nested list 3x3********************************************************************************************************
# Input: Không
# Output:
# [[1,2,3],[4,5,6],[7,8,9]]



# Bài 10 – Lấy phần tử hàng 2, cột 3********************************************************************************************************
# Input: matrix=[[1,2,3],[4,5,6],[7,8,9]]
# Output:
# 6



# Bài 11 – Tạo list từ list khác: x*2 nếu x chẵn
# Input: [1,2,3,4]
# Output:
# [4,8]

# lst=[1,2,3,4]
# lst1=[x*2 for x in lst if x%2==0]
# print(lst1)


# Bài 12 – Lọc số > 5
# Input: [2,5,7,1,9]
# Output:
# [7,9]

# lst=[2,5,7,1,9]
# filtered=[x for x in lst if x>5]
# print(filtered)

# Bài 13 – Map nhân đôi tất cả phần tử
# Input: [1,2,3]
# Output:
# [2,4,6]

# lst=[1,2,3]
# doubled=[x*2 for x in lst]
# print(doubled)

# Bài 14 – Tính tổng list với reduce
# Input: [1,2,3,4]
# Output:
# 10

# lst = [1,2,3,4]
# total = reduce(lambda x,y: x+y, lst)
# print(total)

# Bài 15 – Tìm phần tử lớn nhất bằng list comprehension
# Input: [3,5,1,9]
# Output:
# 9

# lst=[3,5,1,9]
# max_value=max(lst)
# print(max_value)

# Bài 16 – Tìm phần tử nhỏ nhất
# Input: [3,5,1,9]
# Output:
# 1

# lst=[3,5,1,9]
# min_value=min(lst)
# print(min_value)

# Bài 17 – Tổng bình phương
# Input: [1,2,3]
# Output:
# 14

# lst=[1,2,3]
# squared_sum=sum(x**2 for x in lst)
# print(squared_sum)

# Bài 18 – Tổng lập phương
# Input: [1,2,3]
# Output:
# 36

# lst=[1,2,3]
# cubed_sum=sum(x**3 for x in lst)
# print(cubed_sum)

# Bài 19 – Lọc số chẵn
# Input: [1,2,3,4,5]
# Output:
# [2,4]

# lst=[1,2,3,4,5]
# even_numbers=[x for x in lst if x%2==0]
# print(even_numbers)

# Bài 20 – Lọc số lẻ
# Input: [1,2,3,4,5]
# Output:
# [1,3,5]

# lst=[1,2,3,4,5]
# odd_numbers=[x for x in lst if x%2!=0]
# print(odd_numbers)


# Bài 21 – Đảo ngược list
# Input: [1,2,3]
# Output:
# [3,2,1]

# lst=[1,2,3]
# reversed_lst=lst[::-1]
# print(reversed_lst)

# Bài 22 – Loại bỏ trùng lặp
# Input: [1,2,2,3,1]
# Output:
# [1,2,3]

# lst=[1,2,2,3,1]
# unique_lst=list(set(lst))
# print(unique_lst)

# Bài 23 – Ghép hai list
# Input: [1,2]+[3,4]
# Output:
# [1,2,3,4]

# lst1=[1,2]
# lst2=[3,4]
# combined_lst=lst1+lst2
# print(combined_lst)


# Bài 24 – Nhân đôi list
# Input: [1,2]*3
# Output:
# [1,2,1,2,1,2]

# lst=[1,2]
# doubled_lst=lst*3
# print(doubled_lst)

# Bài 25 – Lọc > x
# Input: [1,5,3,7], x=3
# Output:
# [5,7]

# lst=[1,5,3,7]
# x=3
# filtered_lst=[i for i in lst if i>x]
# print(filtered_lst)

# Bài 26 – Lọc <= x
# Input: [1,5,3,7], x=3
# Output:
# [1,3]

# lst=[1,5,3,7]
# x=3
# filtered_lst=[i for i in lst if i<=x]
# print(filtered_lst)


# Bài 27 – Kiểm tra tất cả True
# Input: [True,True,False]
# Output:
# False

# lst=[True,True,True]
# all_true=all(lst)
# print(all_true)

# Bài 28 – Kiểm tra ít nhất 1 True
# Input: [False,False,True]
# Output:
# True

# lst=[False,False,False]
# any_true=any(lst)
# print(any_true)


# Bài 29 – Chuyển list số thành string
# Input: [1,2,3]
# Output:
# '123'

# lst=[1,2,3]
# str_lst=''.join(map(str,lst))
# print(str_lst)

# Bài 30 – Chuyển list string thành số
# Input: ['1','2','3']
# Output:
# [1,2,3]

# n=list(map(int,input("Nhập vào danh sách: ").split()))
# kq=[]
# for i in n:
#     if i not in kq:
#         kq.append(i)
# print(kq)

# Bài 31 – Tổng list từ input
# Input: 3 5 7
# Output:
# 15

# n=list(map(int,input("Nhập vào danh sách: ").split()))
# kq=[]
# for i in n:
#     if i not in kq:
#         kq.append(i)
# print(kq)

# Bài 32 – Trung bình list từ input
# Input: 3 5 7
# Output:
# 5.0

# lst=list(map(int,input("Nhập vào danh sách: ").split()))
# average=sum(lst)/len(lst)
# print(average)

# Bài 33 – Tìm max trong list từ input
# Input: 3 5 7
# Output:
# 7

# lst=[3,5,7]
# max_value=max(lst)
# print(max_value)

# Bài 34 – Tìm min
# Input: 3 5 7
# Output:
# 3

# lst=[3,5,7]
# min_value=min(lst)
# print(min_value)

# Bài 35 – Đếm phần tử > x
# Input: [1,5,3,7], x=4
# Output:
# 2

# lst=[1,5,3,7]
# x=4
# count=0
# for i in lst:
#     if i>x:
#         count+=1
# print(count)

# Bài 36 – Đếm phần tử < x
# Input: [1,5,3,7], x=4
# Output:
# 2

# lst=[1,5,3,7]
# x=4
# dem=0
# for i in range (len(lst)):
#     if lst[i]<x:
#         dem+=1
# print(dem)

# Bài 37 – Kiểm tra phần tử tồn tại
# Input: [1,2,3], 2
# Output:
# True

# lst=[1,2,3]
# x=2
# if x in lst:
#     print("True")
# else:
#     print("False")

# Bài 38 – Kiểm tra phần tử không tồn tại
# Input: [1,2,3], 5
# Output:
# False

# n=list(map(int,input("Nhập vào danh sách: ").split()))
# kq=[]
# for i in n:
#     if i not in kq:
#         kq.append(i)
# print(kq)

# Bài 39 – Tạo ma trận 3x3 số 0
# Input: Không
# Output:
# [[0,0,0],[0,0,0],[0,0,0]]

# matrix = [[0]*3 for _ in range(3)]

# print(matrix)

# Bài 40 – Tăng mỗi phần tử lên 1
# Input: [1,2,3]
# Output:
# [2,3,4]

# n=list(map(int,input("Nhập vào danh sách: ").split()))
# kq=[]  
# for i in n:
#     if i not in kq:
#         kq.append(i)
# print(kq)