import tkinter as tk
from tkinter import messagebox, filedialog
import sqlite3  # cơ sở dữ liệu
import csv  # xuất file csv
import os  # kiểm tra file excel đã tồn tại chưa
# VỀ GIAO DIỆN
try:
    from openpyxl import Workbook
    CO_OPENPYXL = True
except:
    CO_OPENPYXL = False

# DATABASE
conn = sqlite3.connect("quanly_hocsinh.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS admin (
    username TEXT PRIMARY KEY,
    password TEXT NOT NULL
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS hocsinh (
    maks TEXT PRIMARY KEY,
    hoten TEXT NOT NULL,
    lop TEXT NOT NULL,
    Eloitinh TEXT NOT NULL,
    toan REAL,
    van REAL,
    anh REAL,
    ly REAL,
    hoa REAL,
    sinh REAL,
    dtb REAL,
    xeploai TEXT
)
""")

cursor.execute("SELECT * FROM admin WHERE username = ?", ("admin",))
if cursor.fetchone() is None:
    cursor.execute("INSERT INTO admin VALUES (?, ?)", ("admin", "admin123"))
    conn.commit()

# Hmaf xứ lý
def tinh_dtb(toan, van, anh, ly, hoa, sinh):
    return round((toan + van + anh + ly + hoa + sinh) / 6, 2)

def xep_loai(dtb):
    if dtb >= 9:
        return "Xuất sắc"
    elif dtb >= 8:
        return "Giỏi"
    elif dtb >= 6.5:
        return "Khá"
    elif dtb >= 5:
        return "Trung bình"
    else:
        return "Yếu"
    
def kiem_tra_diem(*ages):
    for diem in ages:
        if diem < 0 or diem > 10:
            return False
    return True

def lay_du_lieu_form():
    mahs = entry_maks.get().strip()
    hoten = entry_hoten.get().strip()
    lop = entry_lop.get().strip()
    gioitinh = cb_gioitinh.get()
    
    try:
        toan = float(entry_toan.get().strip())
        van = float(entry_van.get().strip())
        anh = float(entry_anh.get().strip())
        ly = float(entry_ly.get().strip())
        hoa = float(entry_hoa.get().strip())
        sinh = float(entry_sinh.get().strip())
    except:
        return None
    
    return (mahs, hoten, lop, gioitinh, toan, van, anh, ly, hoa, sinh)

def xoa_form():
    entry_mahs.delete(0, tk.END)
    entry_hoten.delete(0, tk.END)
    entry_lop.delete(0, tk.END)
    cb_gioitinh.set("Nam")
    entry_toan.delete(0, tk.END)
    entry_van.delete(0, tk.END)
    entry_anh.delete(0, tk.END)
    entry_ly.delete(0, tk.END)
    entry_hoa.delete(0, tk.END)
    entry_sinh.delete(0, tk.END)
    
    
def doi_mau_xep_loai(xeploai):
    if xeploai == "Giỏi":
        return "#16a34a"
    elif xeploai == "Khá":
        return "#2563eb"
    elif xeploai == "Trung bình":
        return "#ca8a04"
    else:
        return "#dc2626"
    
def hien_thi_ds(order_mode="macdinh"):
    for item in tree.get_children():
        tree.delete(item)
    
    if order_mode == "gioi_den_yeu":
        cursor.execute("""
        SELECT * FROM hocsinh
        ORDER BY
            CASE
                WHEN 'Giỏi' THEN 1
                WHEN 'Khá' THEN 2
                WHEN 'Trung bình' THEN 3
                When 'Yếu' THEN 4
                END,
            dtb DESC
        """)
    elif order_mode == "dtb_giam":
        cursor.execute("SELECT * FROM hocsinh ORDER BY dtb DESC")
    else:
        cursor.execute("SELECT * FROM hocsinh ORDER BY lop, hoten")
        
    ds = cursor.fetchall()
    
    for row in ds:
        tag = row[11]
        tree.insert("", tk.END, values=row, tags=(tag,))
    
    tree.tag_configure("Giỏi", foreground = "#16a34a")
    tree.tag_configure("Khá", foreground = "#2563eb")
    tree.tag_configure("Trung bình", foreground = "#ca8a04")
    tree.tag_configure("Yếu", foreground = "#dc2626")
    
    lbl_tong_hs.config(text="Tổng Học Sinh: " + str(len(ds)))
    cap_nhat_thong_ke()
    
def them_hocsinh():
    data = lay_du_lieu_form()
    if data is None:
        messagebox.showerror("Lỗi", "Điểm phải là số")
        return
        
    mahs, hoten, lop, gioitinh, toan, van, anh, ly, hoa, sinh = data
    
    if mahs == "" or hoten == "" or lop == "":
        messagebox.showerror("Thông báo", "Vui lòng nhập đầy đủ thông tin")
        return
        
    if not kiem_tra_diem(toan, van, anh, ly, hoa, sinh):
        messagebox.showerror("Lỗi", "Điểm phải từ 0 đến 10")
        return
        dtb = tinh_dtb(toan, van, anh, ly, hoa, sinh)
    xeploai = xep_loai(dtb)

    try:
        cursor.execute("""
        INSERT INTO hocsinh VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (mahs, hoten, lop, gioitinh, toan, van, anh, ly, hoa, sinh, dtb, xeploai))
        conn.commit()
        messagebox.showinfo("Thông báo", "Thêm học sinh thành công")
        xoa_form()
        hien_thi_ds()
    except:
        messagebox.showerror("Lỗi", "Mã học sinh đã tồn tại")
        
# CRUD
# C: CREAT: THÊM
# R: READ: HIỂN THỊ
# U: UPDATE: SỬA
# D: DELETE: XÓA

def sua_hocsinh():  #update
    data = lay_du_lieu_form()
    if data is None:
        messagebox.showerror("Lỗi", "Điểm phải là số")
        return
        
    mahs, hoten, lop, gioitinh, toan, van, anh, ly, hoa, sinh = data
    
    if mahs == "":
        messagebox.showerror("Thông báo", "Chọn học sinh cần sửa")
        return
        
    if not kiem_tra_diem(toan, van, anh, ly, hoa, sinh):
        messagebox.showerror("Lỗi", "Điểm phải từ 0 đến 10")
        return
        
    dtb = tinh_dtb(toan, van, anh, ly, hoa, sinh)
    xeploai = xep_loai(dtb)
    
    cursor.execute("""
    UPDATE hocsinh
    SET hoten = ?, lop = ?, Eloitinh = ?, toan = ?, van = ?, anh = ?, ly = ?, hoa = ?, sinh = ?, dtb = ?, xeploai = ?
    WHERE maks = ?
    """, (hoten, lop, gioitinh, toan, van, anh, ly, hoa, sinh, dtb, xeploai, mahs))
    conn.commit()
    
    if cursor.rowcount == 0:
        messagebox.showerror("Lỗi", "Không tìm thấy mã học sinh để sửa")
    else:
        messagebox.showinfo("Thông báo", "Sửa thông tin thành công")
    xoa_form()
    hien_thi_ds()
    
def xoa_hocsinh():  #delete
    mahs = entry_mahs.get().strip()
    if mahs == "":
        messagebox.showwarning("Thông báo", "Chọn học sinh cần xóa")
        return
        
    hoi = messagebox.askyesno("Xác nhận", "Bạn có chắc muốn xóa học sinh này?")
    if not hoi:
        return
        
    cursor.execute("DELETE FROM hocsinh WHERE maks = ?", (mahs,))
    conn.commit()
    
    if cursor.rowcount == 0:
        messagebox.showerror("Lỗi", "Không tìm thấy học sinh")
    else:
        messagebox.showinfo("Thông báo", "Xóa thành công")
        xoa_form()
        hien_thi_ds()
        
def chon_dong(event):
    selected = tree.focus()
    if selected = "":
        return
    
        values = tree.item(selected, "values")
        if not values:
            return
                
        entry_mahs.delete(0, tk.END)
        entry_mahs.insert(0, values[0])
        
        entry_hoten.delete(0, tk.END)
        entry_hoten.insert(0, values[1])
        
        entry_lop.delete(0, tk.END)
        entry_lop.insert(0, values[2])
        
        cb_gioitinh.set(values[3])
        
        entry_toan.delete(0, tk.END)
        entry_toan.insert(0, values[4])
        
        entry_van.delete(0, tk.END)
        entry_van.insert(0, values[5])
        
        entry_anh.delete(0, tk.END)
        entry_anh.insert(0, values[6])
        
        entry_ly.delete(0, tk.END)
        entry_ly.insert(0, values[7])
        
        entry_hoa.delete(0, tk.END)
        entry_hoa.insert(0, values[8])
        
        entry_sinh.delete(0, tk.END)
        entry_sinh.insert(0, values[9])

def tim_kiem():
    tukhoa = entry_timkiem.get().strip()
    loai = cb_timkiem.get()
    
    for item in tree_tim.get_children():
        tree_tim.delete(item)
        
    if tukhoa == "":
        messagebox.showwarning("Thông báo", "Nhập từ khóa để tìm kiếm")
        return
        
    if loai == "Mã học sinh":
        cursor.execute("SELECT * FROM hocsinh WHERE maks LIKE ?", ("%" + tukhoa + "%",))
    elif loai == "Họ tên":
        cursor.execute("SELECT * FROM hocsinh WHERE hoten LIKE ?", ("%" + tukhoa + "%",))
    else:
        cursor.execute("SELECT * FROM hocsinh WHERE lop LIKE ?", ("%" + tukhoa + "%",))
        
    ds = cursor.fetchall()
    for row in ds:
        tree_tim.insert("", tk.END, values=row)
        
    lbl_kq_tim.config(text="Kết quả tìm kiếm: " + str(len(ds)))
    
def cap_nhat_thong_ke():
    for item in tree_thongke.get_children():
        tree_thongke.delete(item)
        
    cursor.execute("SELECT COUNT(*)FROM hocsinh")
    tong = cursor.fetchone()[0]
    
    cursor.execute("SELECT COUNT(*) FROM hocsinh WHERE xeploai='Giỏi")
    gioi = cursor.fetchone()[0]
    
    cursor.execute("SELECT COUNT(*) FROM hocsinh WHERE xeploai='Khá")
    kha = cursor.fetchone()[0]
    
    cursor.execute("SELECT COUNT(*) FROM hocsinh WHERE xeploai='Trung bình")
    tb = cursor.fetchone()[0]
    
    cursor.execute("SELECT COUNT(*) FROM hocsinh WHERE xeploai='Yếu")
    yeu = cursor.fetchone()[0]
    
    lbl_stat_tong.config(text=str(tong))
    lbl_stat_gioi.config(text=str(gioi))
    lbl_stat_kha.config(text=str(kha))
    lbl_stat_tb.config(text=str(tb))
    lbl_stat_yeu.config(text=str(yeu))
    
    cursor.execute("""
    SELECT lop, COUNT(*), ROUND(AVG(dtb), 2)
    FROM hocsinh
    GROUP BY lop
    ORDER BY lop
    """)
    
    ds_lop = cursor.fetchall()
    for row in ds_lop:
        tree_thongke.insert("", tk.END, values=row)

def xuat_csv():
    file_path = filedialog.asksaveasfilename(
        defaultextension=".csv",
        filetypes=[("CSV files", "*.csv")],
        title="Lưu file CSV"
    )
    if not file_path:
        return
    
    cursor.execute("SELECT * FROM hocsinh ORDER BY lop, hoten")
    ds = cursor.fetchall()
    
    with open(file_path, mode="w", newline="", encoding="utf-8-sig") as f:
        writer = csv.writer(f)
        writer.writerow(["Mã HS", "Họ tên", "Lop", "Giới tinh", "Toán", "Văn", "Anh", "Lý", "Hóa", "Sinh", "ĐTB", "Xếp loại"])
        for row in ds:
            writer.writerow(row)
    
    messagebox.showinfo("Thông báo", "Xuất CSV thành công")

def xuat_excel():
    if not CO_OPENPYXL:
        messagebox.showerror("Thiếu thư viện", "Máy bạn chưa có openpyxl.\ncài bằng lệnh:\npip install openpyxl")
        return
    
    file_path = filedialog.asksaveasfilename(
        defaultextension=".xlsx",
        filetypes=[("Excel files", "*.xlsx")],
        title="Lưu file Excel"
    )
    if not file_path:
        return
    
    wb = Workbook()
    ws = wb.active
    ws.title = "DanhSachHocSinh"
    
    headers = ["Mã HS", "Họ tên", "Lớp", "Giới tính", "Toán", "Văn", "Anh", "Lý", "Hóa", "Sinh", "ĐTB", "Xếp loại"]
    ws.append(headers)
    
    # Thêm dữ liệu vào file Excel
    # ...
    
    wb.save(file_path)
    messagebox.showinfo("Thông báo", "Xuất file Excel thành công")

    def sap_xep_gioi_den_yeu():
        hien_thi_ds("gioi_den_yeu")


def sap_xep_dtb_giam():
    hien_thi_ds("dtb_giam")


def hien_tat_ca():
    hien_thi_ds("macdinh")
    

# 
# GIAO DIỆN CHÍNH
# 

def mo_ung_dung():
    global app 
    global entry_mahs, entry_hoten, entry_lop
    global cb_gioitinh, entry_toan, entry_van, entry_anh, entry_ly, entry_hoa, entry_sinh
    global tree, tree_tim, tree_thongke
    global lbl_tong_hs, entry_timkiem, cb_timkiem, lbl_kq_tim
    global lbl_stat_tong, lbl_stat_gioi, lbl_stat_kha, lbl_stat_tb, lbl_stat_yeu

    login.destroy()

    app = tk.Tk()
    app.title("PHẦN MỀM QUẢN LÍ HỌC SINH")
    app.geometry("1420x780")
    app.configure(bg="#eef2ff")

    style = ttk.Style()
    style.theme_use("clam")

    style.configure("TNotebook", background="#eef2ff", borderwidth=0)
    style.configure("TNotebook.Tab", font=("Arial", 12, "bold"), padding=(20, 10))
    style.map("TNotebook.Tab", background=[("selected", "#2563eb")], foreground=[("selected", "white")])

    style.configure("Treeview",
                    font=("Arial", 10),
                    rowheight=28,
                    background="white",
                    fieldbackground="white",
                    foreground="black")
    style.configure("Treeview.Heading",
                    font=("Arial", 10, "bold"),
                    background="#dbeafe",
                    foreground="#1e3a8a")

    top_bar = tk.Frame(app, bg="#1e3a8a", height=70)
    top_bar.pack(fill="x")

    tk.Label(
        top_bar,
        text="HỆ THỐNG QUẢN LÍ HỌC SINH",
        font=("Arial", 22, "bold"),
        bg="#1e3a8a",
        fg="white"
    ).pack(side="left", padx=20, pady=15)

    tk.Label(
        top_bar,
        text="Admin: admin",
        font=("Arial", 12, "bold"),
        bg="#1e3a8a",
        fg="#bfdbfe"
    ).pack(side="right", padx=20)

    notebook = ttk.Notebook(app)
    notebook.pack(fill="both", expand=True, padx=12, pady=12)

    # ================= TAB 1 =================
    tab1 = tk.Frame(notebook, bg="#eef2ff")
    notebook.add(tab1, text="Quản lí học sinh")

    left = tk.Frame(tab1, bg="white", bd=0, relief="flat")
    left.place(x=10, y=10, width=360, height=670)

    right = tk.Frame(tab1, bg="white", bd=0, relief="flat")
    right.place(x=385, y=10, width=1010, height=670)

    tk.Label(left, text="Thông tin học sinh", font=("Arial", 18, "bold"), bg="white", fg="#1e3a8a").pack(pady=15)

    labels = [
        "Mã học sinh", "Họ tên", "Lớp", "Giới tính",
        "Toán", "Văn", "Anh", "Lý", "Hóa", "Sinh"
    ]

    for i, text in enumerate(labels):
        tk.Label(left, text=text, font=("Arial", 11, "bold"), bg="white", fg="#334155").place(x=25, y=70 + i * 45)

    entry_mahs = tk.Entry(left, font=("Arial", 11), bd=1, relief="solid")
    entry_mahs.place(x=140, y=70, width=190)

    entry_hoten = tk.Entry(left, font=("Arial", 11), bd=1, relief="solid")
    entry_hoten.place(x=140, y=115, width=190)

    entry_lop = tk.Entry(left, font=("Arial", 11), bd=1, relief="solid")
    entry_lop.place(x=140, y=160, width=190)
cb_gioitinh = ttk.Combobox(left, font=("Arial", 11), state="readonly", values=["Nam", "Nữ"])
    cb_gioitinh.place(x=140, y=205, width=190)
    cb_gioitinh.set("Nam")

    entry_toan = tk.Entry(left, font=("Arial", 11), bd=1, relief="solid")
    entry_toan.place(x=140, y=250, width=190)

    entry_van = tk.Entry(left, font=("Arial", 11), bd=1, relief="solid")
    entry_van.place(x=140, y=295, width=190)

    entry_anh = tk.Entry(left, font=("Arial", 11), bd=1, relief="solid")
    entry_anh.place(x=140, y=340, width=190)

    entry_ly = tk.Entry(left, font=("Arial", 11), bd=1, relief="solid")
    entry_ly.place(x=140, y=385, width=190)

    entry_hoa = tk.Entry(left, font=("Arial", 11), bd=1, relief="solid")
    entry_hoa.place(x=140, y=430, width=190)

    entry_sinh = tk.Entry(left, font=("Arial", 11), bd=1, relief="solid")
    entry_sinh.place(x=140, y=475, width=190)

    tk.Button(left, text="Thêm", font=("Arial", 11, "bold"), bg="#16a34a", fg="white",
              command=them_hocsinh, bd=0).place(x=25, y=545, width=90, height=40)

    tk.Button(left, text="Sửa", font=("Arial", 11, "bold"), bg="#2563eb", fg="white",
              command=sua_hocsinh, bd=0).place(x=130, y=545, width=90, height=40)

    tk.Button(left, text="Xóa", font=("Arial", 11, "bold"), bg="#dc2626", fg="white",
              command=xoa_hocsinh, bd=0).place(x=235, y=545, width=90, height=40)

    tk.Button(left, text="Làm mới", font=("Arial", 11, "bold"), bg="#64748b", fg="white",
              command=xoa_form, bd=0).place(x=90, y=600, width=170, height=40)

    tk.Label(right, text="Danh sách học sinh", font=("Arial", 18, "bold"), bg="white", fg="#1e3a8a").place(x=20, y=15)

    tk.Button(right, text="Tất cả", font=("Arial", 10, "bold"), bg="#475569", fg="white",
              command=hien_tat_ca, bd=0).place(x=20, y=60, width=90, height=35)

    tk.Button(right, text="Giỏi đến yếu", font=("Arial", 10, "bold"), bg="#0f766e", fg="white",
              command=sap_xep_gioi_den_yeu, bd=0).place(x=125, y=60, width=120, height=35)

    tk.Button(right, text="ĐTB giảm dần", font=("Arial", 10, "bold"), bg="#7c3aed", fg="white",
              command=sap_xep_dtb_giam, bd=0).place(x=260, y=60, width=120, height=35)

    tk.Button(right, text="Xuất CSV", font=("Arial", 10, "bold"), bg="#ea580c", fg="white",
              command=xuat_csv, bd=0).place(x=700, y=60, width=110, height=35)

    tk.Button(right, text="Xuất Excel", font=("Arial", 10, "bold"), bg="#15803d", fg="white",
              command=xuat_excel, bd=0).place(x=825, y=60, width=120, height=35)

    columns = (
        "mahs", "hoten", "lop", "gioitinh",
        "toan", "van", "anh", "ly", "hoa", "sinh",
        "dtb", "xeploai"
    )

    tree = ttk.Treeview(right, columns=columns, show="headings")
    tree.place(x=20, y=115, width=960, height=500)

    tieu_de = [
        "Mã HS", "Họ tên", "Lớp", "Giới tính",
        "Toán", "Văn", "Anh", "Lý", "Hóa", "Sinh",
"ĐTB", "Xếp loại"
    ]

    widths = [80, 170, 70, 80, 60, 60, 60, 60, 60, 60, 70, 90]

    for col, text, width in zip(columns, tieu_de, widths):
        tree.heading(col, text=text)
        tree.column(col, width=width, anchor="center")

    tree.column("hoten", anchor="w")

    scroll_y = ttk.Scrollbar(right, orient="vertical", command=tree.yview)
    tree.configure(yscrollcommand=scroll_y.set)
    scroll_y.place(x=980, y=115, height=500)

    tree.bind("<<TreeviewSelect>>", chon_dong)

    lbl_tong_hs = tk.Label(right, text="Tổng học sinh: 0", font=("Arial", 12, "bold"), bg="white", fg="#dc2626")
    lbl_tong_hs.place(x=20, y=630)

    # ================= TAB 2 =================
    tab2 = tk.Frame(notebook, bg="#eef2ff")
    notebook.add(tab2, text="Tìm kiếm")

    frame_tim = tk.Frame(tab2, bg="white")
    frame_tim.place(x=20, y=20, width=1370, height=650)

    tk.Label(frame_tim, text="Tìm kiếm học sinh", font=("Arial", 18, "bold"), bg="white", fg="#1e3a8a").place(x=20, y=20)

    cb_timkiem = ttk.Combobox(frame_tim, state="readonly", font=("Arial", 11),
                              values=["Mã học sinh", "Họ tên", "Lớp"])
    cb_timkiem.place(x=20, y=70, width=180)
    cb_timkiem.set("Họ tên")

    entry_timkiem = tk.Entry(frame_tim, font=("Arial", 11), bd=1, relief="solid")
    entry_timkiem.place(x=220, y=70, width=300, height=30)

    tk.Button(frame_tim, text="Tìm kiếm", font=("Arial", 11, "bold"), bg="#2563eb", fg="white",
              command=tim_kiem, bd=0).place(x=540, y=68, width=120, height=35)

    lbl_kq_tim = tk.Label(frame_tim, text="Kết quả tìm: 0", font=("Arial", 12, "bold"), bg="white", fg="#dc2626")
    lbl_kq_tim.place(x=680, y=72)

    tree_tim = ttk.Treeview(frame_tim, columns=columns, show="headings")
    tree_tim.place(x=20, y=130, width=1310, height=470)

    for col, text, width in zip(columns, tieu_de, widths):
        tree_tim.heading(col, text=text)
        tree_tim.column(col, width=width, anchor="center")
    tree_tim.column("hoten", anchor="w")

    scroll_y2 = ttk.Scrollbar(frame_tim, orient="vertical", command=tree_tim.yview)
    tree_tim.configure(yscrollcommand=scroll_y2.set)
    scroll_y2.place(x=1330, y=130, height=470)

    # ================= TAB 3 =================
    tab3 = tk.Frame(notebook, bg="#eef2ff")
    notebook.add(tab3, text="Thống kê")

    # thẻ thống kê
    def tao_the(parent, x, y, mau, ten, variable_name):
        frame = tk.Frame(parent, bg=mau, bd=0)
        frame.place(x=x, y=y, width=250, height=110)
        tk.Label(frame, text=ten, font=("Arial", 13, "bold"), bg=mau, fg="white").pack(pady=(20, 5))
        lbl = tk.Label(frame, text="0", font=("Arial", 24, "bold"), bg=mau, fg="white")
        lbl.pack()
        return lbl

    lbl_stat_tong = tao_the(tab3, 30, 30, "#2563eb", "Tổng học sinh", "tong")
    lbl_stat_gioi = tao_the(tab3, 310, 30, "#16a34a", "Học sinh giỏi", "gioi")
    lbl_stat_kha = tao_the(tab3, 590, 30, "#0ea5e9", "Học sinh khá", "kha")
    lbl_stat_tb = tao_the(tab3, 870, 30, "#ca8a04", "Trung bình", "tb")
    lbl_stat_yeu = tao_the(tab3, 1150, 30, "#dc2626", "Học sinh yếu", "yeu")

    frame_lop = tk.Frame(tab3, bg="white")
    frame_lop.place(x=30, y=180, width=1340, height=470)

    tk.Label(frame_lop, text="Thống kê theo lớp", font=("Arial", 18, "bold"), bg="white", fg="#1e3a8a").place(x=20, y=20)

    tree_thongke = ttk.Treeview(frame_lop, columns=("lop", "soluong", "dtb"), show="headings")
    tree_thongke.place(x=20, y=80, width=1280, height=340)

    tree_thongke.heading("lop", text="Lớp")
    tree_thongke.heading("soluong", text="Số lượng học sinh")
    tree_thongke.heading("dtb", text="Điểm trung bình lớp")

    tree_thongke.column("lop", width=300, anchor="center")
    tree_thongke.column("soluong", width=400, anchor="center")
    tree_thongke.column("dtb", width=400, anchor="center")

    scroll_y3 = ttk.Scrollbar(frame_lop, orient="vertical", command=tree_thongke.yview)
    tree_thongke.configure(yscrollcommand=scroll_y3.set)
    scroll_y3.place(x=1300, y=80, height=340)

    hien_thi_ds()
    app.mainloop()
    
# ĐĂNG NHẬP 

def dang_nhap():
    user = entry_user.get().strip()
    pw = entry_pass.get().strip()
    cursor.execute("SELECT * FROM admin WHERE username = ? AND password = ? ", (user, pw))
    admin = cursor.fetchone()
    if admin:
        messagebox.showinfo("Thông bao", "Đang nhập thành công")
        no_ung_dung()
    else:
        messagebox.showerror("Loi", "Sai tai khoan hoặc mat khau")

def nhan_enter(event):
    dang_nhap()

login = tk.Tk()
login.title("Đăng nhập Admin")
login.geometry("500x350")
login.configure(bg="#dbeafe")
login.resizable(False, False)

frame_login = tk.Frame(login, bg="white")
frame_login.place(x=55, y=40, width=390, height=260)

tk.Label(frame_login, text="ĐANG NHẬP HỆ THỐNG", font=("Arial", 18, "bold"), bg="white", fg="#1e3a8a").pack(pady=25)

tk.Label(frame_login, text="Tên đăng nhập", font=("Arial", 12, "bold"), bg="white", fg="#334155").place(x=35, y=80)
entry_user = tk.Entry(frame_login, font=("Arial", 12), bd=1, relief="solid")
entry_user.place(x=160, y=88, width=180)

tk.Label(frame_login, text="Mật khẩu", font=("Arial", 12, "bold"), bg="white", fg="#334155").place(x=35, y=125)
entry_pass = tk.Entry(frame_login, font=("Arial", 12), bd=1, relief="solid", show="*")
entry_pass.place(x=160, y=125, width=180)

tk.Button(frame_login, text="Đăng nhập", font=("Arial", 12, "bold"), bg="#2563eb", fg="white", bd=0, command=dang_nhap).place(x=130, y=180, width=130, height=40)

tk.Label(frame_login, text="Tài khoản mặc định: admin / admin123", font=("Arial", 10), bg="white", fg="#64748b").place(x=78, y=235)

login.bind("<Return>", nhan_enter)
login.mainloop()

conn.close()
root.mainloop()




#  import sqlite3 ( Cơ sở dữ liệu )

# # 1. Kết nối (tạo tệp example.db)
# conn = sqlite3.connect('example.db')
# cursor = conn.cursor()

# # 2. Tạo bảng
# cursor.execute('''
#     CREATE TABLE IF NOT EXISTS users (
#         id INTEGER PRIMARY KEY AUTOINCREMENT,
#         name TEXT NOT NULL,
#         age INTEGER
#     )
# ''')

# # 3. Thêm dữ liệu (Parameterized Query - an toàn)
# user = ('Nguyen Van A', 25)
# cursor.execute('INSERT INTO users (name, age) VALUES (?, ?)', user)

# # 4. Lưu thay đổi
# conn.commit()

# # 5. Truy vấn dữ liệu
# cursor.execute('SELECT * FROM users')
# rows = cursor.fetchall()
# for row in rows:
#     print(row)

# # 6. Đóng kết nối
# conn.close()
