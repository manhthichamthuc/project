import tkinter as tk  from tkinter import ttk, messagebox
import sqlite3 # cơ sở dữ liệu

# =========================
# KẾT NỐI DATABASE 
# =========================
conn = sqlite3.connect("hocsinh.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS hocsinh (
    mahs TEXT PRIMARY KEY,
    hoten TEXT,
    lop TEXT,
    gioitinh TEXT,
    toan REAL,
    van REAL,
    anh REAL,
    dtb REAL,
    xeploai TEXT
)
""")
conn.commit()


# =========================
# HÀM XỬ LÝ
# =========================
def tinh_dtb(toan, van, anh):
    return round((toan + van + anh) / 3, 2)


def xep_loai(dtb):
    if dtb >= 8:
        return "Giỏi"
    elif dtb >= 6.5:
        return "Khá"
    elif dtb >= 5:
        return "Trung bình"
    else:
        return "Yếu"


def clear_input():
    entry_mahs.delete(0, tk.END)
    entry_hoten.delete(0, tk.END)
    entry_lop.delete(0, tk.END)
    combo_gioitinh.set("Nam")
    entry_toan.delete(0, tk.END)
    entry_van.delete(0, tk.END)
    entry_anh.delete(0, tk.END)


def hien_thi_du_lieu():
    for item in tree.get_children():
        tree.delete(item)

    cursor.execute("SELECT * FROM hocsinh")
    ds = cursor.fetchall()

    for row in ds:
        tree.insert("", tk.END, values=row)

    lbl_tong.config(text="Tổng học sinh: " + str(len(ds)))
def them_hocsinh():
    mahs = entry_mahs.get().strip()
    hoten = entry_hoten.get().strip()
    lop = entry_lop.get().strip()
    gioitinh = combo_gioitinh.get().strip()
    toan = entry_toan.get().strip()
    van = entry_van.get().strip()
    anh = entry_anh.get().strip()

    if mahs == "" or hoten == "" or lop == "" or toan == "" or van == "" or anh == "":
        messagebox.showwarning("Thông báo", "Vui lòng nhập đầy đủ thông tin")
        return

    try:
        toan = float(toan)
        van = float(van)
        anh = float(anh)
    except:
        messagebox.showerror("Lỗi", "Điểm phải là số")
        return

    if toan < 0 or toan > 10 or van < 0 or van > 10 or anh < 0 or anh > 10:
        messagebox.showerror("Lỗi", "Điểm phải từ 0 đến 10")
        return

    dtb = tinh_dtb(toan, van, anh)
    xeploai = xep_loai(dtb)

    try:
        cursor.execute("""
        INSERT INTO hocsinh VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (mahs, hoten, lop, gioitinh, toan, van, anh, dtb, xeploai))
        conn.commit()
        messagebox.showinfo("Thông báo", "Thêm học sinh thành công")
        clear_input()
        hien_thi_du_lieu()
    except:
        messagebox.showerror("Lỗi", "Mã học sinh đã tồn tại")


def sua_hocsinh():
    mahs = entry_mahs.get().strip()
    hoten = entry_hoten.get().strip()
    lop = entry_lop.get().strip()
    gioitinh = combo_gioitinh.get().strip()
    toan = entry_toan.get().strip()
    van = entry_van.get().strip()
    anh = entry_anh.get().strip()

    if mahs == "":
        messagebox.showwarning("Thông báo", "Hãy chọn học sinh cần sửa")
        return

    try:
        toan = float(toan)
        van = float(van)
        anh = float(anh)
    except:
        messagebox.showerror("Lỗi", "Điểm phải là số")
        return

    if toan < 0 or toan > 10 or van < 0 or van > 10 or anh < 0 or anh > 10:
        messagebox.showerror("Lỗi", "Điểm phải từ 0 đến 10")
        return

    dtb = tinh_dtb(toan, van, anh)
    xeploai = xep_loai(dtb)
 
    cursor.execute("""
    UPDATE hocsinh
    SET hoten=?, lop=?, gioitinh=?, toan=?, van=?, anh=?, dtb=?, xeploai=?
    WHERE mahs=?
    """, (hoten, lop, gioitinh, toan, van, anh, dtb, xeploai, mahs))
    conn.commit()

    messagebox.showinfo("Thông báo", "Sửa thông tin thành công")
    clear_input()
    hien_thi_du_lieu()


def xoa_hocsinh():
    mahs = entry_mahs.get().strip()
    if mahs == "":
        messagebox.showwarning("Thông báo", "Hãy chọn học sinh cần xóa")
        return

    hoi = messagebox.askyesno("Xác nhận", "Bạn có chắc muốn xóa học sinh này không?")
    if hoi:
        cursor.execute("DELETE FROM hocsinh WHERE mahs=?", (mahs,))
        conn.commit()
        messagebox.showinfo("Thông báo", "Xóa thành công")
        clear_input()
        hien_thi_du_lieu()


def tim_kiem():
    tukhoa = entry_timkiem.get().strip()
    for item in tree.get_children():
        tree.delete(item)
        
    cursor.execute("""
    SELECT * FROM hocsinh
    WHERE mahs LIKE ? OR hoten LIKE ?
    """, ('%' + tukhoa + '%', '%' + tukhoa + '%', '%' + tukhoa + '%'))
        
    ds = cursor.fetchall()
    for row in ds:
        tree.insert("", tk.END, values=row)
    lb1_tong.config(text="Tổng học sinh: " + str(len(ds)))
    
    def chon_dong(event):
        selected = tree.focus()
        if selected == "":
            return
        
        values = tree.item(selected, "values")
        
        entry_mahs.delete(0, tk.END)
        entry_mahs.insert(0, values[0])
        
        entry_hoten.delete(0, tk.END)
        entry_hoten.insert(0, values[1])
        
        entry_lop.delete(0, tk.END)
        entry_lop.insert(0, values[2])
        
        combo_gioitinh.set(values[3])
        
        entry_toan.delete(0, tk.END)
        entry_toan.insert(0, values[4])
        
        entry_van.delete(0, tk.END)
        entry_van.insert(0, values[5])
        
        entry_anh.delete(0, tk.END)
        entry_anh.insert(0, values[6])
        
        


# giao diện

import tkinter as tk
from tkinter import ttk

root = tk.Tk()
root.title("QUẢN LÍ HỌC SINH")
root.geometry("1150x650")
root.configure(bg="#dbeafe")

# ====== TITLE ======
title = tk.Label(
    root,
    text="PHẦN MỀM QUẢN LÍ HỌC SINH",
    font=("Arial", 20, "bold"),
    bg="#1d4ed8",
    fg="white",
    pady=10
)
title.pack(fill=tk.X)




# Khung nhập liệu
frame_input = tk.Frame(root, bg="white", bd=2, relief="groove")
frame_input.place(x=20, y=70, width=350, height=540)

tk.Label(frame_input, text="Thông tin học sinh", font=("Arial", 16, "bold"), bg="white", fg="#dd4ed").pack(pady=10)

tk.Label(frame_input, text="Mã học sinh", font=("Arial", 12), bg="white").place(x=20, y=60)
entry_mahs = tk.Entry(frame_input, font=("Arial", 12))
entry_mahs.place(x=140, y=60, width=180)

tk.Label(frame_input, text="Họ tên", font=("Arial", 12), bg="white").place(x=20, y=100)
entry_hoten = tk.Entry(frame_input, font=("Arial", 12))
entry_hoten.place(x=140, y=100, width=183)

tk.Label(frame_input, text="Lớp", font=("Arial", 12), bg="white").place(x=20, y=140)
entry_lop = tk.Entry(frame_input, font=("Arial", 12))
entry_lop.place(x=140, y=140, width=180)

tk.Label(frame_input, text="Giới tính", font=("Arial", 12), bg="white").place(x=20, y=180)
combo_gioitinh = ttk.Combobox(frame_input, font=("Arial", 12), state="readonly")
combo_gioitinh["values"] = ["Nam", "Nữ"]
combo_gioitinh.place(x=140, y=180, width=180)
combo_gioitinh.set("Nam")

tk.Label(frame_input, text="Điểm Toán", font=("Arial", 12), bg="white").place(x=20, y=220)
entry_toan = tk.Entry(frame_input, font=("Arial", 12))
entry_toan.place(x=140, y=220, width=180)

tk.Label(frame_input, text="Điểm Văn", font=("Arial", 12), bg="white").place(x=20, y=260)
entry_van = tk.Entry(frame_input, font=("Arial", 12))
entry_van.place(x=140, y=260, width=180)

tk.Label(frame_input, text="Điểm Anh", font=("Arial", 12), bg="white").place(x=20, y=300)
entry_anh = tk.Entry(frame_input, font=("Arial", 12))
entry_anh.place(x=140, y=300, width=180)

btn_them = tk.Button(frame_input, text="Thêm", front=("Arial", 12, "bold") bg="#22c55e", fg="white", command=them_hocsinh)
btn_them.place(x=20, y=370, width=90, height=40))

btn_sua = tk.Button(frame_input, text="Sửa", front=("Arial", 12, "bold") bg="#eab308", fg="white", command=sua_hocsinh)
btn_sua.place(x=130, y=370, width=90, height=40
              
btn_xoa = tk.Button(frame_input, text="Xóa", front=("Arial", 12, "bold") bg="#ef4444", fg="white", command=xoa_hocsinh)
btn_xoa.place(x=240, y=370, width=90, height=40)

btn_clear = tk.button(flame_input, text="làm mới", front=("Arial", 12, "bold") bg="#3b82f6", fg="white", command=clear_input)
btn_clear.place(x=90, y=430, width=160, height=40)

# khung bên phải
flame_right = tk.Frame(root, bg="white", bd=2, relief="groove")
flame_right.place(x=390, y=70, width=740, height=540)

tk.label(flame_right, text ="tim kiem" front=("Arial", 14, "bold") bg="white").place(x=20, y=20)


entry_timkiem = tk.Entry(frame_right, font=("Arial", 12))
entry_timkiem.place(x=120, y=20, width=250)

btn_tim = tk.Button(frame_right, text="Tìm", font=("Arial", 12, "bold"), bg="#2563eb", fg="white", command=tim_kiem)
btn_tim.place(x=390, y=18, width=80, height=32)

btn_hienthi = tk.Button(frame_right, text="Hiển thị tất cả", font=("Arial", 12, "bold"), bg="#64748b", fg="white", command=hien_thi_du_lieu)
btn_hienthi.place(x=490, y=18, width=150, height=32)

# Bảng
columns = ("mahs", "hoten", "lop", "gioitinh", "toan", "van", "anh", "dtb", "xeploai")
tree = ttk.Treeview(frame_right, columns=columns, show="headings")

tree.heading("mahs", text="Mã HS")
tree.heading("hoten", text="Họ tên")
tree.heading("lop", text="Lớp")
tree.heading("gioitinh", text="Giới tính")
tree.heading("toan", text="Toán")
tree.heading("van", text="Văn")
tree.heading("anh", text="Anh")
tree.heading("dtb", text="ĐTB")
tree.heading("xeploai", text="Xếp loại")

tree.column("mahs", width=80)
tree.column("hoten", width=170)
tree.column("lop", width=70)
tree.column("gioitinh", width=80)
tree.column("toan", width=60)
tree.column("van", width=60)
tree.column("anh", width=60)
tree.column("dtb", width=60)
tree.column("xeploai", width=90)

tree.place(x=20, y=70, width=690, height=400)

scroll_y = ttk.Scrollbar(frame_right, orient="vertical", command=tree.yview)
tree.configure(yscrollcommand=scroll_y.set)
scroll_y.place(x=710, y=70, height=400)

tree.bind("<<TreeviewSelect>>", chon_dong)

lbl_tong = tk.Label(frame_right, text="Tổng học sinh: 0", font=("Arial", 12, "bold"), bg="white", fg="#dc2626")
lbl_tong.place(x=20, y=490)

hien_thi_du_lieu()

root.mainloop()

conn.close()
              
              
              


# Buttons
btn_frame = tk.Frame(left_frame, bg="white")
btn_frame.pack(pady=20)

tk.Button(btn_frame, text="Thêm", bg="#22c55e", fg="white", width=10).grid(row=0, column=0, padx=5)
tk.Button(btn_frame, text="Sửa", bg="#eab308", fg="white", width=10).grid(row=0, column=1, padx=5)
tk.Button(btn_frame, text="Xóa", bg="#ef4444", fg="white", width=10).grid(row=0, column=2, padx=5)

tk.Button(left_frame, text="Làm mới", bg="#3b82f6", fg="white", width=20).pack(pady=10)

# ====== RIGHT FRAME ======
right_frame = tk.Frame(main_frame, bg="white", bd=1, relief="solid")
right_frame.place(x=360, y=0, width=760, height=550)

# Search
search_frame = tk.Frame(right_frame, bg="white")
search_frame.pack(fill="x", pady=10, padx=10)

tk.Label(search_frame, text="Tìm kiếm", bg="white",
         font=("Arial", 12, "bold")).pack(side="left", padx=5)

search_entry = tk.Entry(search_frame, width=40)
search_entry.pack(side="left", padx=5)

tk.Button(search_frame, text="Tìm", bg="#2563eb", fg="white", width=10).pack(side="left", padx=5)
tk.Button(search_frame, text="Hiển thị tất cả", bg="#6b7280", fg="white", width=15).pack(side="left", padx=5)

# Table
columns = ("Mã HS", "Họ tên", "Lớp", "Giới tính",
           "Toán", "Văn", "Anh", "ĐTB", "Xếp loại")

table_frame = tk.Frame(right_frame)
table_frame.pack(fill="both", expand=True, padx=10, pady=5)

tree = ttk.Treeview(table_frame, columns=columns, show="headings")

for col in columns:
    tree.heading(col, text=col)
    tree.column(col, anchor="center", width=80)

scroll = ttk.Scrollbar(table_frame, orient="vertical", command=tree.yview)
tree.configure(yscroll=scroll.set)

tree.pack(side="left", fill="both", expand=True)
scroll.pack(side="right", fill="y")

# Footer
tk.Label(right_frame, text="Tổng học sinh: 0",
         fg="red", bg="white", font=("Arial", 11, "bold")).pack(anchor="w", padx=10, pady=5)

root.mainloop()