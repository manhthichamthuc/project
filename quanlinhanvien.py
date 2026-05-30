# # 1. load_data()   

# # 👉 Tải dữ liệu từ database lên bảng (Treeview)

# #  2. add_employee()

# # 👉 Thêm nhân viên mới vào database

# #  3. update_employee()

# # 👉 Sửa thông tin nhân viên đã chọn

# #  4. delete_employee()

# # 👉 Xóa nhân viên đang chọn

# #  5. search_employee()

# # 👉 Tìm nhân viên theo tên hoặc chức vụ

# # 6. select_employee(event)

# # 👉 Khi click vào bảng → đổ dữ liệu lên form

# #  7. clear_form()

# # 👉 Xóa trắng các ô nhập

# # 8. validate_input() (khuyên dùng thêm)

# # 👉 Kiểm tra dữ liệu nhập có hợp lệ không (trống, sai kiểu...)
# #  9. exit_app() (tuỳ chọn)

# # 👉 Thoát chương trình

# #  10. sort_data() (nâng cao)

# # 👉 Sắp xếp dữ liệu theo cột (tên, tuổi, lương...)
# root.mainloop()


import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3

# ================= DATABASE =================
conn = sqlite3.connect("employees.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS employees (
    id INTEGER PRIMARY KEY,
    name TEXT,
    age INTEGER,
    role TEXT
)
""")
conn.commit()


root = tk.Tk()
root.title("Quản lý nhân viên")
root.geometry("1200x600")
root.config(bg="#f0f0f0")
root.resizable(False, False)


id_var = tk.StringVar()
name_var = tk.StringVar()
age_var = tk.StringVar()
salary_var = tk.StringVar()
role_var = tk.StringVar()
search_var = tk.StringVar()


# Load data
def load_data():
    for row in tree.get_children():
        tree.delete(row)

    cursor.execute("SELECT * FROM employees")
    rows = cursor.fetchall()

    for row in rows:
        tree.insert("", tk.END, values=row)


def validate_input():
    if id_var.get() == "" or name_var.get() == "" or age_var.get() == "" or salary_var.get() == "" or role_var.get() == "":
        messagebox.showerror("Error", "Please fill all fields")
        return False

    if not age_var.get().isdigit():
        messagebox.showerror("Error", "Age must be number")
        return False

    return True









def clear_form():
    global selected_id
    name_entry.delete(0, tk.END)
    age_entry.delete(0, tk.END)
    salary_entry.delete(0, tk.END)
    position_combo.set("")
    selected_id = None
    
# Hàm hiển thị nhân viên
def load_table(data=None):
    # Xóa dữ liệu cũ trong bảng
    for i in tree.get_children():
        tree.delete(i)
    if data is None:
        data = employees
    # Thêm dữ liệu mới vào bảng
    for emp in data:
        tree.insert("", tk.END, values=emp)

# Hàm thêm nhân viên
def add_employee(): 
    global current_id 
    name = name_entry.get() 
    age = age_entry.get() 
    position = position_combo.get()
    salary = salary_entry.get()
    if name =="" or age =="" or position == "" or salary =="": 
        messagebox.showwarning("Cảnh Báo", "Vui lòng điền đầy đủ thông tin") 
        return  
    employees.append((current_id, name, age, position, salary )) 
    current_id += 1 
    load_table() 
    clear_form() 
    messagebox.showinfo("Thành Công", "Thêm nhân viên thành công")

# chọn nhân viên
def select_employee(event):  
    global selected_id   
    selected = tree.focus() 
    if selected =="": 
        return 
    values = tree.item(selected, "values") 
    name_entry.delete(0, tk.END)
    age_entry.delete(0, tk.END)
    position_combo.set("")
    salary_entry.delete(0, tk.END)  
    name_entry.insert(0, values[1]) 
    age_entry.insert(0, values[2])
    position_combo.set(values[3])
    salary_entry.insert(0, values[4])
    selected_id = int(values[0])

    #cập nhật dữ liệu mới lại
# chỉnh nhân viên
def update_employee():
    global selected_id
    selected = tree.focus()

    if not selected:
        messagebox.showerror("Error", "Select employee first")
        return

    if validate_input():

        cursor.execute("""
        UPDATE employees
        SET name=?, age=?, role=?, salary=?
        WHERE id=?
        """, (
            name_var.get(),
            age_var.get(),
            role_var.get(),
            salary_var.get(),
            id_var.get()
        ))

        conn.commit()
        load_data()
        clear_form()

        messagebox.showinfo("Success", "Employee updated")

# xóa nhân viên
def delete_employee():
    selected = tree.focus()

    if not selected:
        messagebox.showerror("Error", "Select employee first")
        return

    answer = messagebox.askyesno("Confirm", "Delete this employee?")

    if answer:
        cursor.execute("DELETE FROM employees WHERE id=?", (id_var.get(),))
        conn.commit()

        load_data()
        clear_form()

        messagebox.showinfo("Success", "Employee deleted")

# tìm nhân viên
def search_employee():

    keyword = search_var.get()

    for row in tree.get_children():
        tree.delete(row)

    cursor.execute("""
    SELECT * FROM employees
    WHERE name LIKE ? OR role LIKE ?
    """, (
        f"%{keyword}%",
        f"%{keyword}%"
    ))

    rows = cursor.fetchall()

    for row in rows:
        tree.insert("", tk.END, values=row)

# xóa form
def clear_form():
    id_var.set("")
    name_var.set("")
    age_var.set("")
    salary_var.set("")
    role_var.set("")

# thoát
def exit_app():
    root.destroy()

# ================= LEFT FRAME =================
left_frame = tk.Frame(root, bg="#0a0a3c", width=300)
left_frame.pack(side="left", fill="y")

title = tk.Label(
    left_frame,
    text="Thông tin nhân viên",
    bg="#0a0a3c",
    fg="white",
    font=("Arial", 20, "bold")
)
title.pack(pady=20)

# Labels + Entries
fields = [
    ("ID", id_var),
    ("Tên", name_var),
    ("Tuổi", age_var),
    ("Lương", salary_var),
    ("Chức vụ", role_var)
]

y = 80

for label_text, var in fields:

    tk.Label(
        left_frame,
        text=label_text,
        bg="#0a0a3c",
        fg="white",
        font=("Arial", 12)
    ).place(x=20, y=y)

    tk.Entry(
        left_frame,
        textvariable=var,
        width=25
    ).place(x=100, y=y)

    y += 50
    


# Buttons
btn_style = {
    "width": 12,
    "font": ("Arial", 10, "bold")
}


def make_button(text, color, command):
    return tk.Button(
        left_frame,                
        text=text,                 
        bg=color,                  
        fg="white",                
        font=("Arial", 10, "bold"),
        bd=0,                      
        relief="flat",            
        cursor="hand2",            
        activebackground=color,  
        activeforeground="white", 
        command=command           
    )


tk.Button(left_frame, text="Add", bg="#4CAF50", fg="white",
          command=add_employee, **btn_style).place(x=20, y=300)

tk.Button(left_frame, text="Update", bg="#2196F3", fg="white",
          command=update_employee, **btn_style).place(x=150, y=300)

tk.Button(left_frame, text="Delete", bg="#f44336", fg="white",
          command=delete_employee, **btn_style).place(x=20, y=360)

tk.Button(left_frame, text="Clear", bg="#9C27B0", fg="white",
          command=clear_form, **btn_style).place(x=150, y=360)

tk.Button(left_frame, text="Exit", bg="black", fg="white",
          command=exit_app, **btn_style).place(x=85, y=420)


# ================= RIGHT FRAME =================
right_frame = tk.Frame(root, bg="white")
right_frame.pack(side="right", fill="both", expand=True)

# Search
search_frame = tk.Frame(right_frame, bg="white")
search_frame.pack(fill="x", pady=10)

tk.Label(
    search_frame,
    text="Search:",
    bg="white",
    font=("Arial", 12)
).pack(side="left", padx=10)

tk.Entry(
    search_frame,
    textvariable=search_var,
    width=30
).pack(side="left")

tk.Button(
    search_frame,
    text="Search",
    command=search_employee,
    bg="#2196F3",
    fg="white"
).pack(side="left", padx=10)

tk.Button(
    search_frame,
    text="Show All",
    command=load_data,
    bg="#4CAF50",
    fg="white"
).pack(side="left")

# ================= TABLE =================
columns = ("ID", "Name", "Age", "Salary", "Role")

tree = ttk.Treeview(
    right_frame,
    columns=columns,
    show="headings",
    height=20
)

for col in columns:
    tree.heading(col, text=col)
    tree.column(col, width=150)

tree.pack(fill="both", expand=True, padx=20, pady=20)

# Scrollbar
scrollbar = ttk.Scrollbar(tree, orient="vertical", command=tree.yview)
tree.configure(yscroll=scrollbar.set)
scrollbar.pack(side="right", fill="y")

# Event select
tree.bind("<ButtonRelease-1>", select_employee)

# Load data first time
load_data()

root.mainloop()

# Close DB
conn.close()