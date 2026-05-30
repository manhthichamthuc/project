# # import tkinter as tk
# # root = tk.Tk()
# # root.title("Xin chao tkinter")
# # root.geometry("400x300")
# # # hiển thị chữ
# # label = tk.Label(root, text="Xin chao Tkiner", font=('Arial', 14), fg="#00fa43", background= "#160078")
# # label.pack()
# # # hiển thị nút button

# # button=tk.Button(root, text="mua", fg="red", background= "blue")
# # button.pack()

# # # hiển thị ô nhập
# # entry=tk.Entry(root, fg="red")
# # entry.pack()

# # # hiển thị combobox
# # combo=ttk.Combobox(root, values=["Python", "Java", "C++"])
# # combo.pack()

# # root.mainloop()





# # Bài 1 – Tạo cửa sổ đơn giản
# # Input: –
# # Output: Cửa sổ 400x300 hiển thị

# # import tkinter as tk
# # root = tk.Tk()
# # root.title("Cửa sổ đơn giản")
# # root.geometry("400x300")
# # root.mainloop()

# # Bài 2 – Thêm tiêu đề cửa sổ
# # Input: "Cửa sổ Tkinter"
# # Output: Title hiển thị

# # import tkinter as tk
# # root = tk.Tk()
# # root.title("Cửa sổ Tkinter")
# # root.geometry("400x300") 
# # root.mainloop()



# # Bài 3 – Thêm nhãn Label
# # Input: "Xin chào"
# # Output: Label hiển thị chữ "Xin chào"

# # import tkinter as tk
# # root = tk.Tk()
# # root.title("Cửa sổ Tkinter")
# # root.geometry("400x300") 
# # label = tk.Label(root, text="Xin chào Tkinter", font=("Arial", 14), fg="#d40861", background="#4cd408")
# # label.pack()  



# # root.mainloop()

# # Bài 4 – Label với font lớn
# # Input: font=("Arial",16)
# # Output: Label chữ lớn

# # Input: "Xin chào"
# # Output: Label hiển thị chữ "Xin chào"

# # import tkinter as tk
# # root = tk.Tk()
# # root.title("Cửa sổ Tkinter")
# # root.geometry("400x300") 
# # label = tk.Label(root, text="Xin chào", font=("Arial", 20), fg="#d40861", background="#4cd408")
# # label.pack() 

# # root.mainloop()

# # Bài 5 – Thêm nút Button
# # Input: "Bấm tôi"
# # Output: Nút hiển thị


# # import tkinter as tk
# # root = tk.Tk()
# # root.title("Cửa sổ Tkinter")
# # root.geometry("400x300") 
# # label = tk.Label(root, text="Xin chào", font=("Arial", 20), fg="#d40861", background="#4cd408")
# # label.pack() 
# # def click():
# #     label.config(text="Bạn đã bấm nút")

# # button = tk.Button(root, text="Bấm tôi", command=click)
# # button.pack()

# # root.mainloop()


# # Bài 6 – Button thay đổi text Label
# # Input: Bấm nút
# # Output: Label thay đổi chữ

# # import tkinter as tk
# # root = tk.Tk()
# # root.title("Cửa sổ Tkinter")
# # root.geometry("400x300")
# # label = tk.Label(root, text="Xin chào", font=("Arial", 20), fg="#d40861", background="#4cd408")
# # label.pack()
# # def click():
# #     label.config(text="Bạn đã bấm nút")

# # button = tk.Button(root, text="Bấm tôi", command=click)
# # button.pack()
# # root.mainloop()

# # Bài 7 – Thêm Entry để nhập
# # Input: Người nhập "Tín"
# # Output: Hiển thị "Tín" khi bấm nút 

# # import tkinter as tk
# # root = tk.Tk()
# # root.title("Cửa sổ Tkinter")
# # root.geometry("400x300")
# # label = tk.Label(root, text="Xin chào", font=("Arial", 20), fg="#d40861", background="#4cd408")
# # label.pack()
# # def click():
# #     label.config(text=entry.get())

# # button = tk.Button(root, text="Bấm tôi", command=click)
# # button.pack()
# # entry = tk.Entry(root)
# # entry.pack()
# # root.mainloop()


# # Bài 8 – Lấy giá trị Entry
# # Input: "123"
# # Output: Label hiển thị "123"

# # import tkinter as tk
# # root = tk.Tk()
# # root.title("Cửa sổ Tkinter")
# # root.geometry("400x300")
# # label = tk.Label(root, text="Xin chào", font=("Arial", 20), fg="#d40861", background="#4cd408")
# # label.pack()
# # def click():
# #     label.config(text=entry.get())

# # button = tk.Button(root, text="Bấm tôi", command=click)
# # button.pack()
# # entry = tk.Entry(root)
# # entry.pack()
# # entry = tk.Entry(root)
# # entry.pack()

# # def show_input():
# #     label.config(text=entry.get())

# # button = tk.Button(root, text="Hiển thị", command=show_input)
# # button.pack()



# # root.mainloop()


# # Bài 9 – ComboBox chọn ngôn ngữ
# # Input: Giá trị "Python"
# # Output: ComboBox hiển thị Python

# # import tkinter as tk
# # root = tk.Tk()
# # root.title("Cửa sổ Tkinter")
# # root.geometry("400x300")
# # label = tk.Label(root, text="Xin chào", font=("Arial", 20), fg="#d40861", background="#4cd408")
# # label.pack()
# # from tkinter import ttk

# # combo = ttk.Combobox(root, values=["Python","Java","C++"])
# # combo.pack()
# # combo.current(0)
# # root.mainloop()

# # Bài 10 – Lấy giá trị ComboBox Input: Chọn "C++"
# # Output: Hiển thị "C++"

# # import tkinter as tk
# # root = tk.Tk()
# # root.title("Cửa sổ Tkinter")
# # root.geometry("400x300")
# # label = tk.Label(root, text="Xin chào", font=("Arial", 20), fg="#d40861", background="#4cd408")
# # label.pack()
# # from tkinter import ttk

# # combo = ttk.Combobox(root, values=["Python","Java","C++"])
# # combo.pack()
# # combo.current(0)

# # def show_input():
# #     label.config(text=combo.get())

# # button = tk.Button(root, text="Hiển thị", command=show_input)
# # button.pack()

# # root.mainloop()


# # Bài 11 – ListBox hiển thị danh sách
# # Input: ["Python","Java"]
# # Output: ListBox 2 phần tử

# # import tkinter as tk
# # root = tk.Tk()
# # root.title("Cửa sổ Tkinter")
# # root.geometry("400x300")
# # label = tk.Label(root, text="Xin chào", font=("Arial", 20), fg="#d40861", background="#4cd408")
# # label.pack()
# # from tkinter import ttk

# # listbox = tk.Listbox(root)
# # listbox.pack()
# # listbox.insert(1, "Python")
# # listbox.insert(2, "Java")

# # root.mainloop()

# # Bài 12 – Lấy giá trị ListBox
# # Input: Chọn "Java"
# # Output: Label hiển thị "Java"

# # import tkinter as tk
# # root = tk.Tk()
# # root.title("Cửa sổ Tkinter")
# # root.geometry("400x300")
# # label = tk.Label(root, text="Xin chào", font=("Arial", 20), fg="#d40861", background="#4cd408")
# # label.pack()
# # from tkinter import ttk
# # listbox = tk.Listbox(root)
# # listbox.pack()
# # listbox.insert(1, "Python")
# # listbox.insert(2, "Java")
# # def show_input():
# #     selected = listbox.get(listbox.curselection())
# #     label.config(text=selected)
# # button = tk.Button(root, text="Hiển thị", command=show_input)

# # button.pack()


# # Bài 13 – Thêm Frame để nhóm widget
# # Input: –
# # Output: Frame chứa Label và Button

# # import tkinter as tk
# # root = tk.Tk()
# # root.title("Cửa sổ Tkinter")
# # root.geometry("400x300")
# # frame = tk.Frame(root, bg="#d40861")
# # frame.pack(fill=tk.BOTH, expand=True)
# # label = tk.Label(frame, text="Xin chào", font=("Arial", 20), fg="#ffffff", background="#d40861")
# # label.pack(pady=20)
# # button = tk.Button(frame, text="Bấm tôi", command=lambda: label.config(text="Bạn đã bấm nút"))
# # button.pack()

# # root.mainloop()

# # Bài 14 – Thêm nút nhiều hành động
# # Input: Bấm "Nút1"
# # Output: In ra "Nút1 bấm"

# # import tkinter as tk
# # root = tk.Tk()
# # root.title("Cửa sổ Tkinter")
# # root.geometry("400x300")
# # def nut1():
# #     print("Nút1 bấm")
# # def nut2():
# #     print("Nút2 bấm")
# # button1 = tk.Button(root, text="Nút1", command=nut1)
# # button1.pack()
# # button2 = tk.Button(root, text="Nút2", command=nut2)
# # button2.pack()
# # root.mainloop()

# # Bài 15 – Sự kiện chuột vào Label
# # Input: Chuột hover
# # Output: In ra "Chuột vào Label"

# # import tkinter as tk
# # root = tk.Tk()
# # root.title("Cửa sổ Tkinter")
# # root.geometry("400x300")
# # def on_enter(event):
# #     print("Chuột vào Label")
# # label = tk.Label(root, text="Xin chào", font=("Arial", 20), fg="#d40861", background="#4cd408")
# # label.pack()
# # label.bind("<Enter>", on_enter)

# # root.mainloop()

# # Bài 16 – Button đóng cửa sổ
# # Input: Bấm "Thoát"
# # Output: Cửa sổ đóng

# # import tkinter as tk
# # root = tk.Tk()
# # root.title("Cửa sổ Tkinter")
# # root.geometry("400x300")
# # button = tk.Button(root, text="Thoát", command=root.destroy)
# # button.pack()

# # root.mainloop()


# # Bài 17 – Đổi màu Label khi bấm nút
# # Input: Bấm "Đổi màu"
# # Output: Label màu đỏ

# # import tkinter as tk
# # root = tk.Tk()
# # root.title("Cửa sổ Tkinter")
# # root.geometry("400x300")
# # label = tk.Label(root, text="Xin chào", font=("Arial", 20), fg="#d40861", background="#4cd408")
# # label.pack()
# # button = tk.Button(root, text="Đổi màu", command=lambda: label.config(fg="red"))
# # button.pack()

# # root.mainloop() 

# # Bài 18 – Vẽ hình chữ nhật Canvas
# # Input: –
# # Output: Canvas hiển thị hình chữ nhật

# # import tkinter as tk
# # root = tk.Tk()
# # root.title("Cửa sổ Tkinter")
# # root.geometry("400x300")
# # canvas = tk.Canvas(root, width=200, height=200)
# # canvas.pack()
# # canvas.create_rectangle(50, 50, 150, 150, fill="blue")
# # root.mainloop()

# # Bài 19 – Vẽ hình tròn Canvas
# # Input: –
# # Output: Canvas hiển thị hình tròn

# import tkinter as tk
# root = tk.Tk()
# root.title("Cửa sổ Tkinter")
# root.geometry("400x300")
# canvas = tk.Canvas(root, width=200, height=200)
# canvas.pack()
# canvas.create_oval(50, 50, 150, 150, fill="blue")
# root.mainloop()

# # Bài 20 – Vẽ đường thẳng Canvas
# # Input: –
# # Output: Canvas hiển thị đường thẳng

# import tkinter as tk
# root = tk.Tk()
# root.title("Cửa sổ Tkinter")
# root.geometry("400x300")
# canvas = tk.Canvas(root, width=200, height=200)
# canvas.pack()
# canvas.create_line(50, 50, 150, 150, fill="blue")
# root.mainloop()

# # Bài 21 – Canvas với nhiều hình
# # Input: –
# # Output: Hình chữ nhật + tròn + đường thẳng

# # import tkinter as tk
# # root = tk.Tk()
# # root.title("Cửa sổ Tkinter")
# # root.geometry("400x300")
# # canvas = tk.Canvas(root, width=200, height=200)
# # canvas.pack()
# # canvas.create_rectangle(50, 50, 150, 150, fill="blue")
# # canvas.create_oval(50, 50, 150, 150, fill="red")
# # canvas.create_line(50, 50, 150, 150, fill="green")
# # root.mainloop()

# # Bài 22 – Nhận input số và tính tổng
# # Input: Entry: 5, 10
# # Output: Label hiển thị 15 (note: tổng = a+b)

# import tkinter as tk
# root = tk.Tk()
# root.title("Cửa sổ Tkinter")
# root.geometry("400x300")
# label=tk.Label(root, text="Tổng: ", font=("Arial", 20), fg="#d40861", background="#4cd408")
# label.pack()

# entry1=tk.Entry(root)

# entry1.pack()

# entry2=tk.Entry(root)

# entry2.pack()

# def calculate_sum():
#     a=int(entry1.get())
    
#     b=int(entry2.get())
    
#     total=a+b
    
#     label.config(text=f"Tổng: {total}")
    
# button=tk.Button(root, text="Tính Tổng", command=calculate_sum, fg="orange", background="black")
# button.pack()

# root.mainloop()

# # Bài 23 – Nhận 2 số, tính hiệu
# # Input: Entry: 10, 3
# # Output: 7 

# # Bài 24 – Nhận 2 số, tính nhân
# # Input: Entry: 4,5
# # Output: 20

# # import tkinter as tk
# # root = tk.Tk()
# # root.title("Cửa sổ Tkinter")
# # root.geometry("400x300")
# # label = tk.Label(root, text="Nhân: ", font=("Arial", 20), fg="#d40861", background="#4cd408")
# # label.pack()
# # entry1 = tk.Entry(root)
# # entry1.pack()
# # entry2 = tk.Entry(root)
# # entry2.pack()
# # def calculate_sum():
# #     a = int(entry1.get())
# #     b = int(entry2.get())
# #     total = a * b
# #     label.config(text=f"Nhân: {total}")

# # button = tk.Button(root, text="Tính Nhân", command=calculate_sum)
# # button.pack()

# # root.mainloop()

# # Bài 25 – Nhận 2 số, tính chia
# # Input: Entry: 10,2
# # Output: 5.0

# # import tkinter as tk
# # root = tk.Tk()
# # root.title("Cửa sổ Tkinter")
# # root.geometry("400x300")
# # label = tk.Label(root, text="Chia: ", font=("Arial", 20), fg="#d40861", background="#4cd408")
# # label.pack()
# # entry1 = tk.Entry(root)
# # entry1.pack()
# # entry2 = tk.Entry(root)
# # entry2.pack()
# # def calculate_sum():
# #     a = int(entry1.get())
# #     b = int(entry2.get())
# #     total = a / b
# #     label.config(text=f"Chia: {total}")

# # button = tk.Button(root, text="Tính Chia", command=calculate_sum)
# # button.pack()

# # root.mainloop()

# # Bài 26 – Button xóa Entry
# # Input: Entry: "Text"
# # Output: Entry trống

# # import tkinter as tk
# # root = tk.Tk()
# # root.title("Cửa sổ Tkinter")
# # root.geometry("400x300")
# # label = tk.Label(root, text="Xóa: ", font=("Arial", 20), fg="#d40861", background="#4cd408")
# # label.pack()
# # entry1 = tk.Entry(root)
# # entry1.pack()
# # def calculate_sum():
# #     entry1.delete(0, tk.END)
# # button = tk.Button(root, text="Xóa", command=calculate_sum)
# # button.pack()

# # root.mainloop()

# # Bài 27 – Thêm nhiều Label
# # Input: ["Label1","Label2"]
# # Output: Hiển thị 2 Label 

# # import tkinter as tk
# # root = tk.Tk()
# # root.title("Cửa sổ Tkinter")
# # root.geometry("400x300")
# # label = tk.Label(root, text="Label1", font=("Arial", 20), fg="#d40861", background="#4cd408")
# # label.pack()
# # label = tk.Label(root, text="Label2", font=("Arial", 20), fg="#d40861", background="#4cd408")
# # label.pack()

# # root.mainloop()

# Bài 28 – Thêm nhiều Button
# Input: ["Nút1","Nút2"]
# Output: Hiển thị 2 Button

# import tkinter as tk
# root = tk.Tk()
# root.title("Cửa sổ Tkinter")
# root.geometry("400x300")
# button = tk.Button(root, text="Nút1")
# button.pack()
# button = tk.Button(root, text="Nút2")
# button.pack()

# root.mainloop()

# Bài 29 – Button với lệnh lambda
# Input: Bấm "Click"
# Output: Label hiển thị "Clicked"

# import tkinter as tk
# root =tk.Tk()
# root.title("Cửa sổ Tkinter")
# root.geometry("400x300")
# label = tk.Label(root, text="Label", font=("Arial", 20), fg="#d40861", background="#4cd408")
# label.pack()
# button = tk.Button(root, text="Click", command=lambda: label.config(text="Clicked"))
# button.pack()

# root.mainloop()

# Bài 30 – Entry password
# Input: "12345"
# Output: Hiển thị ***** (show="*")

# import tkinter as tk
# root = tk.Tk()
# root.title("Cửa sổ Tkinter")
# root.geometry("400x300")
# entry = tk.Entry(show="*")
# entry.pack()

# root.mainloop()


# Bài 31 – Scale nhập số
# Input: Scale 0-100
# Output: Lấy giá trị Scale

# import tkinter as tk

# def show_value():
#     value = scale.get()
#     label.config(text=f"gia tri: {value}")

# root = tk.Tk()

# scale = tk.Scale(root, from_=0, to=10000, orient=tk.VERTICAL)
# scale.pack()

# btn = tk.Button(root, text="lay gia tri", command=show_value)
# btn.pack()

# label = tk.Label(root, text="gia tri")
# label.pack()

# root.mainloop()

# Bài 32 – RadioButton chọn giới tính
# Input: Chọn Nam/Nữ
# Output: Label hiển thị giới tính 

# import tkinter as tk

# def hienthichonlua():
#     label.config(text=f"gioi tinh: {gender.get()}")

# root = tk.Tk()

# gender = tk.StringVar()
# gender.set("Nam")

# rb1 = tk.Radiobutton(root, text="Nam", variable=gender, value="Nam", command=hienthichonlua)
# rb1.pack()

# rb2 = tk.Radiobutton(root, text="Nu", variable=gender, value="Nu", command=hienthichonlua)
# rb2.pack()

# label = tk.Label(root, text="Gioi tinh: Nam")
# label.pack()

# root.mainloop()


# Bài 33 – CheckButton
# Input: CheckButton đánh dấu
# Output: Lấy trạng thái True/False


# import tkinter as tk

# def hienthichonlua():
#     label.config(text=f"trạng thái: {trangthai.get()}")

# root = tk.Tk()

# trangthai = tk.BooleanVar()
# trangthai.set(False)

# cb = tk.Checkbutton(root, text="Chọn", variable=trangthai, command=hienthichonlua)
# cb.pack()

# label = tk.Label(root, text="Trạng thái: False")
# label.pack()

# root.mainloop()




# Bài 34 – Menu đơn giản
# Input: Chọn "Open" trong menu
# Output: In ra "Open selected" 

# import tkinter as tk

# def hienthichonlua():
#     print("Open selected")

# root = tk.Tk()

# menu_bar = tk.Menu(root)
# file_menu = tk.Menu(menu_bar, tearoff=0)
# file_menu.add_command(label="Open", command=hienthichonlua)

# menu_bar.add_cascade(label="File", menu=file_menu)

# root.config(menu=menu_bar)

# root.mainloop()


# Bài 35 – Menu thả xuống
# Input: Chọn Edit → Copy
# Output: "Copy selected"

# import tkinter as tk

# def hienthiluachon():
#     print("Copy selected")

# root = tk.Tk()

# menu_bar = tk.Menu(root)
# edit_menu = tk.Menu(menu_bar, tearoff=0)
# edit_menu.add_command(label="Copy", command=hienthiluachon)

# menu_bar.add_cascade(label="Edit", menu=edit_menu)

# root.config(menu=menu_bar)

# root.mainloop() 


# Bài 36 – Thêm Text box
# Input: Nhập "Hello"
# Output: Label hiển thị "Hello"

# import tkinter as tk

# def hienthichuoi():
#     label.config(text=entry.get())

# root = tk.Tk()

# entry = tk.Entry(root)
# entry.pack()

# button = tk.Button(root, text="Hiển thị", command=hienthichuoi)
# button.pack()

# label = tk.Label(root, text=" ")
# label.pack()

# root.mainloop()


# Bài 37 – Scrollbar với Text
# Input: Nhập nhiều dòng
# Output: Scrollbar hoạt động

# import tkinter as tk

# root = tk.Tk()

# text = tk.Text(root, width=40, height=10)
# text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

# scrollbr = tk.Scrollbar(root)
# scrollbr.pack(side=tk.RIGHT, fill=tk.Y)

# text.config(yscrollcommand=scrollbr.set)
# scrollbr.config(command=text.yview)

# root.mainloop()


# Bài 38 – Dialog thông báo
# Input: Bấm nút
# Output: Hiển thị messagebox "Thông báo"


# import tkinter as tk
# from tkinter import messagebox # dialog

# def show_message():
#     messagebox.showwarning("Thong bao", "canh bao")

# root = tk.Tk()
# root.geometry("300x400")

# btn = tk.Button(root, text="Click me", command=show_message)
# btn.pack()

# root.mainloop()







# Bài 40 – Ứng dụng tổng hợp
# Cửa sổ 400x300
# 2 Entry + Button tính tổng
# Label hiển thị kết quả
# ComboBox chọn màu đổi màu Label
# Input: Entry1=5, Entry2=7, Combo chọn "red"
# Output: Label hiển thị 12 màu đỏ

import tkinter as tk
from tkinter import ttk

def tinh():
    try:
        a=int(entry1.get())
        b=int(entry2.get())
        total=a*b
        label.config(text=f"Đap An: {total}")
    except ValueError:
        label.config(text="Vui lòng nhập số hợp lệ")
        
def doimau(event):
    selected_color = combobox.get()
    label.config(fg=selected_color)

root = tk.Tk()
root.geometry("400x300")

entry1 = tk.Entry(root)
entry1.pack()

entry2 = tk.Entry(root)
entry2.pack()

button = tk.Button(root, text="Tính", command=tinh)
button.pack()

label = tk.Label(root, text="Kết quả")
label.pack()

combobox = ttk.Combobox(root, values=["red", "green", "blue", "orange", "purple", "black", "gray", "pink", "yellow", "cyan", "white"])
combobox.pack()
combobox.bind("<<ComboboxSelected>>", doimau)

root.mainloop()