import tkinter as tk
from tkinter import filedialog, messagebox
import os
# ================= CỬA SỔ =================
app = tk.Tk()
app.title("To-Do List")
app.geometry("900x600")
app.resizable(False, False)
app.configure(bg="#1e1e1e")

current_file = None 
dark_mode = True

# ================= HÀM CHỨC NĂNG =================

def new_note():
    global current_file
    if messagebox.askyesno("Tạo mới", "Bạn có muốn tạo mới không?"):
        text_area.delete(1.0, tk.END)
        current_file = None
        update_status("Đã tạo ghi chú mới")

def open_note():
    global current_file
    file = filedialog.askopenfilename(filetypes=[("Text Files","*.txt")])
    if file:
        current_file = file
        with open(file,"r",encoding="utf-8") as f:
            text_area.delete(1.0,tk.END)
            text_area.insert(tk.END,f.read())
        update_status("Đã mở file")

def save_note():
    global current_file
    if current_file:
        with open(current_file,"w",encoding="utf-8") as f:
            f.write(text_area.get(1.0,tk.END))
        update_status("Đã lưu")
    else:
        save_as()

def save_as():
    global current_file
    file = filedialog.asksaveasfilename(defaultextension=".txt")
    if file:
        current_file = file
        save_note()

def find_text():
    text_area.tag_remove("found","1.0",tk.END)
    key = search_entry.get()
    if key:
        start="1.0"
        while True:
            pos = text_area.search(key,start,stopindex=tk.END)
            if not pos: break
            end=f"{pos}+{len(key)}c"
            text_area.tag_add("found",pos,end)
            start=end
        text_area.tag_config("found",background="yellow",foreground="black")  
        update_status(f"Đã tìm thấy '{key}'") 
    else: 
        clear_search_highlight() 
        update_status("Đã xóa tìm kiếm")
def clear_search_highlight(): 
    text_area.tag_remove("found", "1.0", tk.END) 
def clear_search(): 
    search_entry.delete(0,tk.END) 
    clear_search_highlight() 
    update_status("Đã xóa tìm kiếm")
def update_status(msg=""): 
    text = text_area.get(1.0, tk.END) 
    chars=len(text)-1 
    lines = int(text_area.index('end-1c').split('.')[0]) 
    words =  len(text.split())
    name=os.path.basename(current_file) if current_file else "Chưa lưu"
    status.config(text=f"{msg} | {name} | {chars} ký tự | {lines} dòng | {words} từ")
def auto_save(event=None):
    if current_file:
        save_note()
def toggle_mode():
    global dark_mode
    dark_mode = not dark_mode
    bg = "#1e1e1e" if dark_mode else "#ffffff"
    fg = "#ffffff" if dark_mode else "#000000"
    bar = "#2e2e2e" if dark_mode else "#dddddd"

    app.configure(bg=bg)
    text_area.configure(bg=bg, fg=fg, insertbackground=fg)
    status.configure(bg=bar, fg=fg)
    top_bar.configure(bg=bar)

    for w in top_bar.winfo_children():
        w.configure(bg=bar, fg=fg) 
def count_char(event=None):
    content = text_area.get(1.0, tk.END) 
    chars = len(content)-1 
    status.config(text=f"Số ký tự hiện tại: {chars}")    
    update_status()
def on_text_change(event=None): 
    count_char() 
    auto_save()

# ================= THANH TRÊN =================
top_bar = tk.Frame(app, bg="#2e2e2e", height=50)
top_bar.pack(fill=tk.X)

btn_style = {
    "bg":"#3a3a3a",
    "fg":"white",
    "activebackground":"#5e5e5e",
    "activeforeground":"white",
    "font":("Arial",12),
    "width":10,
    "relief":"flat"
}

tk.Button(top_bar,text="Mới",command=new_note,**btn_style).pack(side=tk.LEFT,padx=10,pady=8)
tk.Button(top_bar,text="Mở",command=open_note,**btn_style).pack(side=tk.LEFT,padx=5)
tk.Button(top_bar,text="Lưu",command=save_note,**btn_style).pack(side=tk.LEFT,padx=5)
tk.Button(top_bar,text="Dark/Light",command=toggle_mode,**btn_style).pack(side=tk.LEFT,padx=5)
tk.Button(top_bar, text="Xóa tìm kiếm", command=clear_search, **btn_style).pack(side=tk.RIGHT, padx=5)


auto_save()

def update_task_status():
    total = len(task)
    done = sum(1 for t in task if t["done"].get() == 1)
    status.config(text=f"Tổng: {total} | Hoàn thành: {done} | Còn lại: {total-done}")

def delete_task(frame, task):
    frame.destroy()
    task.remove(task)
    update_task_status()

def add_task():
    text = task_entry.get().strip()
    tag = tag_var.get()
    if not text:
        messagebox.showwarning("Lỗi", "Vui lòng nhập công việc")
        return
    row = tk.Frame(task_list_frame, bg="#1e1e1e")
    row.pack(fill=tk.X, pady=2)
    done_var = tk.IntVar()
    chk = tk.Checkbutton(row, variable=done_var, bg="#1e1e1e", command=update_task_status)
    chk.pack(side=tk.LEFT, padx=5)
    
    del_btn = tk.Button(
    row,
    text="Xóa",
    bg="#ff4d4d",
    fg="white",
    activebackground="#ff6666",
    activeforeground="white",
    font=("Arial", 10),
    relief="flat",
    command=lambda: delete_task(row, task)
)

del_btn.pack(side=tk.RIGHT, padx=5)

task_data = {
    "text": text,
    "tag": tag,
    "done": done_var,
}

tasks.append(task_data)

update_task_status()
    
    


search_entry = tk.Entry(top_bar,font=("Arial",12),width=25,relief="flat")
search_entry.pack(side=tk.RIGHT,padx=10,pady=10)
tk.Button(top_bar,text="Tìm",command=find_text,**btn_style).pack(side=tk.RIGHT)


task_input = tk.Frame(app, bg="#1e1e1e")
task_input.pack(fill=tk.X, pady=10, padx=5)
task_entry = tk.Entry(task_input, font=("Arial", 12), width=40)
task_entry.pack(side=tk.LEFT, padx=5)
tag_var = tk.StringVar()
tag_var.set("Công việc chung")
tag_menu = tk.OptionMenu(task_input, tag_var, "Công việc chung", "Công việc cá nhân", "Học tập", "Dự án")
tag_menu.config(font=("Arial", 12), bg="#3a3a3a", fg="white", relief="flat")
tag_menu["menu"].config(font=("Arial", 12))
tag_menu.pack(side=tk.LEFT, padx=5)
task_list_frame = tk.Frame(app, bg="#1e1e1e")
task_list_frame.pack(fill=tk.BOTH, expand=True, pady=10, padx=5)
tasks = []
# ================= KHUNG SOẠN =================
# text_area = tk.Text(app,font=("Arial",14),bg="#1e1e1e",fg="white",insertbackground="white",relief="flat",padx=10,pady=10)
# text_area.pack(fill=tk.BOTH,expand=True,padx=10,pady=10) 

# text_area = tk.Text(app, font=("Arial",14), bg="#1e1e1e", fg="white", insertbackground="white", relief="flat", padx=10, pady=10)
# text_area.bind(fill=tk.BOTH, expand=True, padx=10, pady=10)

# # ================= STATUS BAR =================
# status = tk.Label(app,text="Ready",anchor=tk.W,bg="#2e2e2e",fg="white",font=("Arial",10))
# status.pack(fill=tk.X,side=tk.BOTTOM)

update_status()
app.mainloop()
