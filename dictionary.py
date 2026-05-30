# nhập dictionary key - value 
# n = int(input("Nhập n: ")) 
# d = {} # dictionary: rỗng 
# for i in range(n): 
#     key = input("Key: ") 
#     value = input("Value: ") 
#     d[key] = value  
# d["Diem"] = 10 
# del d["Diem"]
# print(d)


# # Bài 1 – Tạo dictionary
# # Input: Không
# # Output:
# # {'a':1,'b':2}

# # n = int(input("Nhập n: ")) 
# # d = {} # dictionary: rỗng 
# # for i in range(n): 
# #     key = input("Key: ") 
# #     value = input("Value: ") 
# #     d[key] = value  
# # print(d)

# # Bài 2 – Truy cập giá trị
# # Input: {'name':'Alice','age':20}
# # Output:
# # Alice

# # student = {"name": "Alice", "age": 20}
# # print(student["name"])   # Alice

# n = int(input("Nhập n: ")) 
# d = {} # dictionary: rỗng 
# for i in range(n): 
#     name = input("Name: ") 
#     age = input("Age: ") 
#     d[name] = age  
# print(d)


# # Bài 3 – Thay đổi giá trị
# # Input: {'name':'Alice','age':20} thay age=21
# # Output:
# # {'name':'Alice','age':21}

# # Thay đổi giá trị
# # student["age"] = 21
# # print(student)           # {'name': 'Alice', 'age': 21}

# # n = int(input("Nhập n: ")) 
# # d = {} # dictionary: rỗng 
# # for i in range(n): 
# #     key = input("Key: ") 
# #     value = input("Value: ") 
# #     d[key] = value  
# # d["age"] = 21
# # print(d)

# # Bài 4 – Thêm phần tử
# # Input: {'name':'Alice'}, thêm grade='A'
# # Output:
# # {'name':'Alice','grade':'A'}

# # student["grade"] = "A"

# # n=int(input("Nhập n: "))
# # d = {} # dictionary: rỗng
# # for i in range(n):
# #     key = input("Key: ")
# #     value = input("Value: ")
# #     d[key] = value
# #     student["grade"] = "A"
# # print(d)


# # Bài 5 – Xóa phần tử
# # Input: {'name':'Alice','age':20}, xóa age
# # Output:
# # {'name':'Alice'}

# # del student["age"]
# # print(student)  

# # n=int(input("Nhập n: "))
# # d = {} # dictionary: rỗng
# # for i in range(n):
# #     key = input("Key: ")
# #     value = input("Value: ")
# #     d[key] = value
# #     d["grade"] = "A"
# #     del d["age"]
# # print(d)

# # Bài 6 – Duyệt key
# # Input: {'a':1,'b':2}
# # Output:
# # a
# # b

# n=int(input("Nhập n: "))
# d = {} # dictionary: rỗng
# for i in range(n):
#     key = input("Key: ")
#     value = input("Value: ")
#     d[key] = value
#     for key in d:
#         print(key)

# # Bài 7 – Duyệt value
# # Input: {'a':1,'b':2}
# # Output:
# # 1
# # 2

# n=int(input("Nhập n: "))
# d = {} # dictionary: rỗng
# for i in range(n):
#     key = input("Key: ")
#     value = input("Value: ")
#     d[key] = value
#     for value in d.values():
#         print(value)

# # Bài 8 – Duyệt key-value
# # Input: {'a':1,'b':2}
# # Output:
# # a 1
# # b 2

# n=int(input("Nhập n: "))
# d = {} # dictionary: rỗng
# for i in range(n):
#     key = input("Key: ")
#     value = input("Value: ")
#     d[key] = value
#     for key, value in d.items():
#         print(key, value)

# # Bài 9 – Lấy tất cả key
# # Input: {'a':1,'b':2}
# # Output:
# # dict_keys(['a','b'])

# n=int(input("Nhập n: "))
# d = {} # dictionary: rỗng
# for i in range(n):
#     key = input("Key: ")
#     value = input("Value: ")
#     d[key] = value
#     print(list(d.keys()))


# # Bài 10 – Lấy tất cả value
# # Input: {'a':1,'b':2}
# # Output:
# # dict_values([1,2])

# n=int(input("Nhập n: "))
# d = {} # dictionary: rỗng
# for i in range(n):
#     key = input("Key: ")
#     value = input("Value: ")
#     d[key] = value
#     print(list(d.values()))

# # Bài 11 – Lấy tất cả items
# # Input: {'a':1,'b':2}
# # Output:
# # dict_items([('a',1),('b',2)])

# n=int(input("Nhập n: "))
# d = {} # dictionary: rỗng
# for i in range(n):
#     key = input("Key: ")
#     value = input("Value: ")
#     d[key] = value
#     print(list(d.items()))

# # Bài 12 – Sử dụng get()
# # Input: {'a':1,'b':2}, lấy 'c' với default=0
# # Output:
# # 0
# n=int(input("Nhập n: "))
# d = {} # dictionary: rỗng
# for i in range(n):
#     key = input("Key: ")
#     value = input("Value: ")
#     d[key] = value
#     print(d.get('c', 0))

# Bài 13 – Xóa và trả về value
# Input: {'a':1,'b':2}, pop 'a'
# Output:
# 1
# {'b':2}

# n=int(input("nhập n: "))
# d={}
# for i in range(n):
#     key=input("Key: ")
#     value=input("Value: ")
#     d[key]=value
# d.update({'c':3})
# print(d.pop('a'))
# print(d)

# Bài 14 – Clear dictionary
# Input: {'a':1,'b':2}
# Output:
# {}

# n=int(input("Nhập n: "))
# d={}
# for i in range(n):
#     key=input("Key: ")
#     value=input("Value: ")
#     d[key]=value
# d.clear()
# print(d)

# Bài 15 – Update dictionary
# Input: {'a':1}, update {'b':2}
# Output:
# {'a':1,'b':2}

# n=int(input("Nhập n: "))
# d={}
# for i in range(n):
#     key=input("Key: ")
#     value=input("Value: ")
#     d[key]=value
# d.update({'b':2})
# print(d)

# Bài 16 – Kiểm tra key tồn tại
# Input: {'a':1,'b':2}, key='a'
# Output:
# True

# d = {'a': 1, 'b': 2}
# key = 'a'
# print(key in d)

# Bài 17 – Kiểm tra key không tồn tại
# Input: {'a':1,'b':2}, key='c'
# Output:
# False

# d = {'a': 1, 'b': 2}
# key = 'c'
# print(key in d)



# ***************************# # Bài 18 – Dictionary lồng dictionary
# # Input: {'Alice':{'age':20,'grade':'A'}}
# # Output:
# # {'Alice': {'age': 20, 'grade': 'A'}}

# name = input()
# age = int(input())
# grade = input()
# student = {'name': {'age': age, 'grade': grade}}
# print(student)



# Bài 19 – Truy cập value lồng
# Input: {'Alice':{'age':20,'grade':'A'}}
# Output:
# 20

# student = {'Alice': {'age': 20, 'grade': 'A'}}
# print(student['Alice']['age'])


# Bài 20 – Thêm phần tử lồng
# Input: {'Alice':{'age':20}}, thêm grade='A'
# Output:
# {'Alice': {'age': 20, 'grade': 'A'}}

# student = {'Alice': {'age': 20}}
# student['Alice']['grade'] = 'A'
# print(student)

# Bài 21 – Lặp qua dictionary lồng
# Input: {'Alice':{'age':20,'grade':'A'}}
# Output:
# Alice
# age 20
# grade A

# student = {'Alice':{'age':20, 'grade':'A'}}
# for name, info in student.items():
#     print(name)
#     for key, value in info.items():
#         print(key, value)


# Bài 22 – Dictionary từ list key và list value
# Input: keys=['a','b'], values=[1,2]
# Output:
# {'a':1,'b':2}

# keys = ['a', 'b'] 
# values = [1, 2]
# d = dict(zip(keys, values))  #gom lại
# print(d)


# Bài 23 – Đếm số phần tử
# Input: {'a':1,'b':2,'c':3}
# Output:
# 3

# d = {'a': 1, 'b': 2, 'c': 3}
# print(len(d))

# Bài 24 – Tạo dictionary rỗng
# Input: Không
# Output:
# {}

# d = {}
# print(d)

# Bài 25 – Thêm nhiều phần tử
# Input: {}, thêm {'a':1,'b':2}
# Output:
# {'a':1,'b':2}

# n=int(input("Nhập n: "))
# d={}
# for i in range(n):
#     key=input("Key: ")
#     value=input("Value: ")
#     d[key]=value
    
# d.update({'a':1,'b':2})
# print(d)

# Bài 26 – Dictionary keys thành list
# Input: {'a':1,'b':2}
# Output:
# ['a','b']

# d = {'a': 1, 'b': 2}
# keys = list(d.keys())
# print(keys)


# Bài 27 – Dictionary values thành list
# Input: {'a':1,'b':2}
# Output:
# [1,2]

# d = {'a': 1, 'b': 2}
# values = list(d.values())
# print(values)

# Bài 28 – Dictionary items thành list
# Input: {'a':1,'b':2}
# Output:
# [('a',1),('b',2)]

# d = {'a': 1, 'b': 2}
# items = list(d.items())
# print(items)

# Bài 29 – Kiểm tra dictionary rỗng
# Input: {}
# Output:
# True

# d = {}
# print(len(d) == 0)

# Bài 30 – Lấy tất cả giá trị có điều kiện
# Input: {'a':1,'b':2,'c':3}, value>1
# Output:
# [2,3]

# d = {'a': 1, 'b': 2, 'c': 3}
# ketqua = []
# for i in d.values():
#     if i > 1:
#         ketqua.append(i)
# print(ketqua)


# Bài 31 – Dictionary từ input key-value
# Input: a=1,b=2,c=3
# Output:
# {'a':1,'b':2,'c':3}
# d= {}
# input_str = input("Nhập key-value (vd: a=1,b=2): ")
# pairs = input_str.split(',')
# for pair in pairs:
#     key, value = pair.split('=')
#     d[key] = int(value)
# print(d)



# Bài 32 – Cập nhật value
# Input: {'a':1}, a=5
# Output:
# {'a':5}
# d = {'a': 1}
# d['a'] = 5
# print(d)


# Bài 33 – Xóa key nếu tồn tại
# Input: {'a':1,'b':2}, xóa 'b'
# Output:
# {'a':1}

# d = {'a': 1, 'b': 2}
# if 'b' in d:
#     del d['b']
# print(d)

# Bài 34 – Copy dictionary
# Input: {'a':1,'b':2}
# Output:
# {'a':1,'b':2}

# d= {'a': 1, 'b': 2}
# d_copy = d.copy()
# print(d_copy)

# Bài 35 – Dictionary key là tuple
# Input: {(1,2): "point"}
# Output:
# {(1,2): 'point'}

# d = {(1, 2): "point"}
# print(d)

# Bài 36 – Dictionary value là list
# Input: {'numbers':[1,2,3]}
# Output:
# {'numbers':[1,2,3]}

#  d = {'numbers': [1, 2, 3]}
# print(d)

# Bài 37 – Dictionary từ zip
# Input: keys=['a','b'], values=[1,2]
# Output:
# {'a':1,'b':2}

# keys = ['a', 'b']
# values = [1, 2]
# d = dict(zip(keys, values))
# print(d)


# Bài 38 – Merge 2 dictionary
# Input: {'a':1}, {'b':2}
# Output:
# {'a':1,'b':2}

# d1 = {'a': 1}
# d2 = {'b': 2}
# d1.update(d2)
# print(d1)



# Bài 39 – Dictionary comprehension
# Input: [1,2,3] → value = x*2
# Output:
# {1:2,2:4,3:6}

# arr = [1, 2, 3]
# ketqua = {x:x*2 for x in arr}
# print(ketqua)




# Bài 40 – Filter dictionary
# Input: {'a':1,'b':2,'c':3}, value>1
# Output:
# {'b':2,'c':3}
# data = {'a' :1, 'b' :2, 'c':3}
# ketqua = {k:v for k,v in data.items() if v >1}
# print(ketqua)
