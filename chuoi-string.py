# Bài 1 – In chuỗi
# Yêu cầu: Viết hàm in "Hello Python"
# Input: Không có
# Output:
# Hello Python

# n = "Hello Python"
# print(n)


# Bài 2 – Đếm độ dài chuỗi
# Input: "Python"
# Output:
# 6
 
# n="Python"
# print(len(n))


# Bài 3 – Chuyển chữ hoa
# Input: "Python"
# Output:
# PYTHON

# n="Python"
# print(n.upper())


# Bài 4 – Chuyển chữ thường
# Input: "Python"
# Output:
# python


# n="Python"
# print(n.lower())


# Bài 5 – Xóa khoảng trắng đầu/cuối
# Input: " Hello "
# Output:
# Hello


# n=" Hello "
# print(n.strip())


# Bài 6 – Thay thế ký tự
# Input: "Python", 'P'->'J'
# Output:
# Jython



# n="Python"
# print(n.replace('P', 'J'))  



# Bài 7 – Tách chuỗi theo dấu cách
# Input: "I am Python"
# Output:
# ['I', 'am', 'Python']


# n="I am Python"
# print(n.split())


# Bài 8 – Tìm vị trí ký tự
# Input: "Python", 't'
# Output:
# 2

# n="Python"
# print(n.find('t'))

# Bài 9 – Đếm số lần xuất hiện ký tự
# Input: "banana", 'a'
# Output:
# 3

# n="banana"
# print(n.count('a'))


# Bài 10 – Kiểm tra bắt đầu chuỗi
# Input: "Python", 'Py'
# Output:
# True

# n="Python"
# print(n.startswith('Py'))

# Bài 11 – Kiểm tra kết thúc chuỗi
# Input: "Python", 'on'
# Output:
# True

# n="Python"
# print(n.endswith('on'))

# Bài 12 – Nối chuỗi
# Input: "Hello", "World"
# Output:
# Hello World

# n="Hello"
# m="World"
# print(n+" "+m)


# Bài 13 – Lặp chuỗi
# Input: "Hi ", 3 lần
# Output:
# Hi Hi Hi 

# n="Hi "
# print(n*3)

# Bài 14 – Cắt chuỗi
# Input: "Python", index 0:4
# Output:
# Pyth

# n="Python"
# print(n[0:4])

# Bài 15 – Cắt từ index 2 đến hết
# Input: "Python"
# Output:
# thon

# n="Python"
# print(n[2:])

# Bài 16 – Cắt âm (index âm)
# Input: "Python"
# Output:
# tho

# n="Python"
# print(n[-4:-1])

# Bài 17 – Đảo ngược chuỗi
# Input: "Python"
# Output:
# nohtyP


# n="Python"
# print(n[::-1])

# Bài 18 – Kiểm tra toàn chữ cái
# Input: "Python"
# Output:
# True

# n="Python"
# print(n.isalpha())

# Bài 19 – Kiểm tra toàn số
# Input: "1234"
# Output:
# True

# n="1234"
# print(n.isdigit())

# Bài 20 – Kiểm tra chữ + số********************************************************************************************
# Input: "abc123"
# Output:
# True




# Bài 21 – Kiểm tra toàn khoảng trắng
# Input: " "
# Output:
# True

# n=" "
# print(n.isspace())

# Bài 22 – Tách chuỗi theo dấu phẩy
# Input: "a,b,c,d"
# Output:
# ['a','b','c','d']

# n="a,b,c,d"
# print(n.split(','))

# Bài 23 – Đếm số từ trong chuỗi
# Input: "I am Python"
# Output:
# 3

# n="I am Python"
# print(len(n.split()))

# Bài 24 – Thay thế tất cả chữ cái 'a' bằng 'o'
# Input: "banana"
# Output:
# bonono

# n="banana"
# print(n.replace('a', 'o'))

# Bài 25 – In ký tự từng dòng
# Input: "Python"
# Output:
# P
# y
# t
# h
# o
# n

# n="Python"
# for i in n:
#     print(i)

# Bài 26 – Kiểm tra chuỗi palindrome ***********************************************************************************
# Input: "madam"
# Output:
# True



# Bài 27 – Tách tên và họ
# Input: "Nguyen Van An"
# Output:
# ['Nguyen', 'Van', 'An']

# n="Nguyen Van An"
# print(n.split())

# Bài 28 – Lấy 3 ký tự đầu
# Input: "Python"
# Output:
# Pyt

# n="Python"
# print(n[:3])

# Bài 29 – Lấy 3 ký tự cuối
# Input: "Python"
# Output:
# hon

# n="Python"
# print(n[-3:])

# Bài 30 – Chuyển chuỗi thành list ký tự ***********************************************************************************************
# Input: "Python"
# Output:
# ['P','y','t','h','o','n']



# Bài 31 – Nối list thành chuỗi
# Input: ['P','y','t','h','o','n']
# Output:
# Python

# Bài 32 – Đếm chữ hoa
# Input: "PyThoN"
# Output:
# 3

# n="PyThoN"
# dem=0
# for i in n:
#     if i.isupper():
#         dem+=1
# print(dem)

# Bài 33 – Đếm chữ thường
# Input: "PyThoN"
# Output:
# 3

# n="PyThoN"
# dem=0
# for i in n:
#     if i.islower():
#         dem+=1
# print(dem)

# Bài 34 – Kiểm tra ký tự có phải chữ cái không
# Input: 'A'
# Output:
# True

# n='A'
# print(n.isalpha())

# Bài 35 – Kiểm tra ký tự có phải số không
# Input: '7'
# Output:
# True

# n='7'
# print(n.isdigit())

# Bài 36 – Kiểm tra ký tự khoảng trắng
# Input: ' '
# Output:
# True

# n=' '
# print(n.isspace())

# Bài 37 – Xóa ký tự đầu và cuối
# Input: " hello "
# Output:
# hello

# n=" hello "
# print(n.strip())

# Bài 38 – In ký tự chẵn trong chuỗi
# Input: "Python"
# Output:
# y h n

# n="Python"
# for i in range(1,len(n),2):
    # print(n[i],end=" ")

# Bài 39 – In ký tự lẻ trong chuỗi
# Input: "Python"
# Output:
# P t o

# n="Python"
# for i in range(0,len(n),2):
    # print(n[i],end=" ")

# Bài 40 – Đếm số ký tự đặc biệt
# Input: "Hello@#123"
# Output:
# 2
# Bạn muốn mình làm luôn buổi 9 không?

# n=input()
# dem=0
# for i in n:
#     if not i.isalnum():
#         dem+=1
# print(dem)