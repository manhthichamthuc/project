import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3

conn=sqlite3.connect('co_so_du_lieu.db')

cursor=conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS nhanvien (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    age INTEGER NOT NULL,
    position TEXT NOT NULL,
    salary REAL NOT NULL
)          
""")
conn.commit()



# giao diện

root = tk.Tk()
root.title("Quản lí nhân viên")
root.geometry("1000x600")
root.resizable(False, False)
root.configure(bg="#f5f5f5")

left_frame = tk.Frame(width=300, height=600, bg="#f5f5f5")
left_frame.pack(side=tk.LEFT, fill="y")
left_frame.pack_propagate(False)
left_title = tk.Label(
    left_frame,
    text="THÔNG TIN NHÂN VIÊN",
    bg="#f5f5f5",
    fg="#333333",
    font=("Arial", 16, "bold")
)

left_title.pack(pady=20)

right_frame=tk.Frame(root,width=700, height=900, bg="#f5f5f5")
right_frame.pack(side=tk.RIGHT, fill="y")
left_frame.pack_propagate(False)
right_title = tk.Label(
    right_frame,
    text="DANH SÁCH NHÂN VIÊN",
    bg="#f5f5f5",
    fg="#333333",
    font=("Arial", 16, "bold")
)
right_title.pack(pady=20)




#entry

# tên
tk.Label(left_frame, text="Tên Nhân Viên", font=("Arial", 12), bg="#f5f5f5").pack()
entry_name=tk.Entry(left_frame, width=30)
entry_name.pack(pady=10)

# tuổi
tk.Label(left_frame, text="Tuổi", font=("Arial", 12), bg="#f5f5f5").pack()
entry_Tuoi=tk.Entry(left_frame, width=30)
entry_Tuoi.pack(pady=10)

# chức vụ
tk.Label(left_frame, text="Chức Vụ", font=("Arial", 12), bg="#f5f5f5").pack()
entry_Chuc_Vu=tk.Entry(left_frame, width=30)
entry_Chuc_Vu.pack(pady=10)

# lương
tk.Label(left_frame, text="Lương", font=("Arial", 12), bg="#f5F5F5").pack()
entry_Luong=tk.Entry(left_frame, width=30)
entry_Luong.pack(pady=10)



















# ===== Buttons =====
btn_add = tk.Button(
    left_frame,
    text="Thêm",
    bg="#4CAF50",
    fg="white",
    width=25,
    height=2
)
btn_add.pack(pady=5)

btn_update = tk.Button(
    left_frame,
    text="Sửa",
    bg="#FF9800",
    fg="white",
    width=25,
    height=2
)
btn_update.pack(pady=5)

btn_delete = tk.Button(
    left_frame,
    text="Xóa",
    bg="#F44336",
    fg="white",
    width=25,
    height=2
)
btn_delete.pack(pady=5)

btn_refresh = tk.Button(
    left_frame,
    text="Làm mới",
    bg="#757575",
    fg="white",
    width=25,
    height=2
)
btn_refresh.pack(pady=5)


#




#
def load_data():
    for row in tree.get_children():
        tree.delete(row)

    cursor.execute("SELECT * FROM nhanvien")
    rows = cursor.fetchall()

    for row in rows:
        tree.insert("", "end", values=row)


#
def add_employee():
    name = entry_name.get()
    age = entry_Tuoi.get()
    position = entry_Chuc_Vu.get()
    salary = entry_Luong.get()

    if not name or not age or not position or not salary:
        messagebox.showwarning("Lỗi", "Vui lòng nhập đầy đủ thông tin")
        return

    cursor.execute(
        "INSERT INTO nhanvien (name, age, position, salary) VALUES (?, ?, ?, ?)",
        (name, int(age), position, float(salary))
    )
    conn.commit()
    load_data()
    clear_fields()


#
def delete_employee():
    selected = tree.selection()
    if not selected:
        messagebox.showwarning("Lỗi", "Chọn nhân viên để xóa")
        return

    item = tree.item(selected)
    emp_id = item["values"][0]

    cursor.execute("DELETE FROM nhanvien WHERE id=?", (emp_id,))
    conn.commit()
    load_data()

#
def update_employee():
    selected = tree.selection()
    if not selected:
        messagebox.showwarning("Lỗi", "Chọn nhân viên để sửa")
        return

    emp_id = tree.item(selected)["values"][0]

    cursor.execute("""
        UPDATE nhanvien 
        SET name=?, age=?, position=?, salary=?
        WHERE id=?
    """, (
        entry_name.get(),
        int(entry_Tuoi.get()),
        entry_Chuc_Vu.get(),
        float(entry_Luong.get()),
        emp_id
    ))
    conn.commit()
    load_data()
    
    
    # Tìm kiếm
search_frame = tk.Frame(right_frame, bg="#f5f5f5")
search_frame.pack(pady=(0, 20))

entry_search = tk.Entry(
    search_frame,
    font=("Arial", 11),
    width=38,
    bd=1,
    relief="solid",
)
entry_search.pack(side=tk.LEFT, ipady=4)

btn_search = tk.Button(
    search_frame,
    text="Tìm kiếm",
    bg="#2196F3",
    fg="white",
    font=("Arial", 10, "bold"),
    bd=2,
    width=12,
    height=1,
    relief="raised",
    cursor="hand2"
)
btn_search.pack(side=tk.LEFT, padx=12)

# Bảng hiển thị nhân viên
table_frame = tk.Frame(right_frame, bg="#f5f5f5")
table_frame.pack(fill="both", expand=True, padx=20, pady=(0, 20))

    
columns = ("id", "Tên", "Tuổi", "Chức vụ", "Lương")
tree = ttk.Treeview(table_frame, columns=columns, show="headings", height=20)
tree.heading("id", text="ID")
tree.heading("Tên", text="Tên")
tree.heading("Tuổi", text="Tuổi")
tree.heading("Chức vụ", text="Chức vụ")
tree.heading("Lương", text="Lương")
tree.column("id", width=70, anchor="center")
tree.column("Tên", width=190, anchor="center")
tree.column("Tuổi", width=90, anchor="center")
tree.column("Chức vụ", width=180, anchor="center")
tree.column("Lương", width=130, anchor="center")

scrollbar = ttk.Scrollbar(table_frame, orient="vertical", command=tree.yview)
tree.configure(yscrollcommand=scrollbar.set)

tree.pack(side=tk.LEFT, fill="both", expand=True)
scrollbar.pack(side=tk.RIGHT, fill="y")

# CHỨC NĂNG
def load_data():
    for item in tree.get_children():
        tree.delete(item)
    cursor.execute("SELECT * FROM nhanvien")
    rows = cursor.fetchall()
    for row in rows:
        tree.insert("", tk.END, values=row)

def clear_form():
    entry_name.delete(0, tk.END)
    entry_age.delete(0, tk.END)
    combo_position.set("")
    entry_salary.delete(0, tk.END)
    entry_search.delete(0, tk.END)

def add_employee():
    name = entry_name.get().strip()
    age = entry_age.get().strip()
    position = combo_position.get().strip()
    salary = entry_salary.get().strip()

    if name == "" or age == "" or position == "" or salary == "":
        messagebox.showerror("Lỗi", "Vui lòng điền đầy đủ thông tin")
        return

    try:
        age = int(age)
        salary = float(salary)
    except ValueError:
        messagebox.showerror("Lỗi", "Tuổi phải là số nguyên và lương phải là số thực")
        return

    cursor.execute("INSERT INTO nhanvien (name, age, position, salary) VALUES (?, ?, ?, ?)", (name, age, position, salary))
    conn.commit()
    load_data()
    clear_form()
    messagebox.showinfo("Thành công", "Thêm nhân viên thành công")



root.mainloop()