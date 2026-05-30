import tkinter as tk

root = tk.Tk()
root.title("Cửa sổ chính")
root.geometry("400x300")  # rộng x cao

label = tk.Label(root, text="CHAO", font=("Arial", 14))
label.pack()  # hiển thị label

def click():
    label.config(text="Đã nhấn nút!")

button = tk.Button(root, text="Nhấn vào đây", command=click)
button.pack()

root.mainloop()
