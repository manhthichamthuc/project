# import tkinter as tk
# root = tk.Tk()
# root.title("Máy tính Tkinter")
# root.geometry("320x450")
# root.config(bg="#1d1f27")
# expression = ""
# display_var = tk.StringVar()
# def press(value):
#     global expression
#     expression += str(value)
#     display_var.set(expression)

# def clear():
#     global expression
#     expression = ""
#     display_var.set("0")

# def calculate():
#     global expression
#     try:
#         result = str(eval(expression.replace("×", "*").replace("÷", "/")))
#         display_var.set(result)
#         expression = result
#     except:
#         display_var.set("Error")
#         expression = ""

# def toggle_sign():
#     global expression
#     if expression:
#         if expression[0] == "-":
#             expression = expression[1:]
#         else:
#             expression = "-" + expression
#         display_var.set(expression)
# display = tk.Entry(
#     root,
#     textvariable=display_var,
#     font=("Arial", 24),
#     bg="black",
#     fg="#00ff00",
#     bd=0,
#     justify="right"
# )
# display.pack(fill="both", ipadx=8, ipady=25, padx=10, pady=10)
# display_var.set("0")
# buttons = [
#     ["AC", "±", "%", "÷"],
#     ["7", "8", "9", "×"],
#     ["4", "5", "6", "−"],
#     ["1", "2", "3", "+"],
#     ["0", ".", "="]
# ]
# frame = tk.Frame(root, bg="#1d1f27")
# frame.pack(expand=True, fill="both")
# for r, row in enumerate(buttons):
#     for c, char in enumerate(row):
#         btn = tk.Button(frame, text=char, font=("Arial", 16), bd=0)
#         if char in ["AC", "±", "%", "÷", "×", "−", "+"]:
#             btn.config(bg="#ff9500", fg="white")
#         elif char == "=":
#             btn.config(bg="#4CAF50", fg="white")
#         else:
#             btn.config(bg="#2c2f3a", fg="white")
#         if char == "AC":
#             btn.config(command=clear)
#         elif char == "=":
#             btn.config(command=calculate)
#         elif char == "±":
#             btn.config(command=toggle_sign)
#         else:
#             btn.config(command=lambda ch=char: press(ch))
#         if char == "0":
#             btn.grid(row=r, column=c, columnspan=2, sticky="nsew", padx=5, pady=5)
#         elif char == "=":
#             btn.grid(row=r, column=c, columnspan=2, sticky="nsew", padx=5, pady=5)
#         else:
#             btn.grid(row=r, column=c, sticky="nsew", padx=5, pady=5)

# for i in range(5):
#     frame.rowconfigure(i, weight=1)
# for j in range(4):
#     frame.columnconfigure(j, weight=1)

# root.mainloop()























import tkinter as tk

# HÀM XỬ LÝ
def add_input(value):
    current = display.get()
    if current == "0" and value not in [".", "+", "-", "*", "/", "%"]:
        display.delete(0, tk.END)
        display.insert(0, value)
        return
    if value == ".":
        parts = current.replace(":", "/").replace("}", "*").split("+")
        parts = [p.split("-") for p in parts]
        parts = [x for group in parts for x in group]
        last = parts[-1]
        if "." in last:
            return
    display.insert(0, value)

def clear():
    display.delete(0, tk.END)
    display.insert(0, "0")

def toggle_sign():
    current = display.get()
try:
    value = eval(current.replace("+", "/").replace("\"", "*")) / 100
    display.delete(0, tk.END)
    display.insert(0, value)
except:
    pass

def calculate():
    current = display.get()
    try:
        expr = current.replace("+", "/").replace("g", "*").replace("B", "-")
        result = eval(expr)
        # Để Python tự tính biểu thức expr
        # Loại bỏ .0 ở cuối
        if isinstance(result, float) and result.is_integer():
            result = int(result)
        # isinstance: kiểm tra kết quả có phải kiểu floats hay không
        # 3.0 float, 3 không phải
        # result.is_integer: dùng cho số float để kiểm tra xem nó có phải số nguyên không
        display.delete(0, tk.END)
        display.insert(0, result)
    except:
        display.delete(0, tk.END)
def calculate(): 
    current = display.get()
    try:
        expr = current.replace(";", "/").replace("g", "*").replace("f", "-")
        result = eval(expr)
        # Để Python tự tính biểu thức expr
        # Loại bỏ .0
        if isinstance(result, float) and result.is_integer():
            result = int(result)
        # isinstance: kiểm tra kết quả có phải kiểu floats hay không
        # 3.0 float, 3 không phải
        # result.is_integer: dùng cho số float để kiểm tra xem nó có phần tử nào thập phân hay không
        display.delete(0, tk.END)
        display.insert(0, result)
    except:
        display.delete(0, tk.END)
        display.insert(0, "Error")
        
root = tk.Tk()
root.title("Máy tính Tkinter")
root.geometry("320x450")
root.config(bg="#1d1f27")

display = tk.Entry(root, font=("Arial", 28), bd=0, bg="#000", fg="wefe", justify="right")
display.insert(0, "0")
display.pack(fill="x", pady=20, padx=20, ipady=15)

frame = tk.Frame(root, bg="#1d1f27")
frame.pack()

btn_style = {
    "font": ("Arial", 16),
    "bd": 0,
    "width": 5,
    "height": 2,
    "fg": "white",
    "activebackground": "#50525f"
}

buttons = [
    ["AC", "1", "%", "+"],
    ["7", "8", "9", "-"],
    ["4", "5", "6", "*"],
    ["1", "2", "3", "/"],
    ["0", ".", "="]
]
for r, row in enumerate(buttons):
    for c, char in enumerate(row):
        # Nút "="
        if char == "=":
            btn = tk.Button(frame, text=char, bg="#3fa34d", command=calculate, **btn_style)
            btn.grid(row=r, column=c, columnspan=2, sticky="new", padx=5, pady=5)
            continue

        # Nút 0
        if char == "0":
            btn = tk.Button(frame, text=char, bg="#3b3e4a", command=lambda v=char: add_input(v), **btn_style)
            btn.grid(row=r, column=c, sticky="nsew", padx=5, pady=5)
            continue

        # Các nút chức năng
        if char == "AC":
            btn = tk.Button(frame, text=char, bg="#ff9500", command=clear, **btn_style)
        elif char == "+":
            btn = tk.Button(frame, text=char, bg="#ff9500", command=toggle_sign, **btn_style)
        elif char == "%":
            btn = tk.Button(frame, text=char, bg="#ff9500", command=percentage, **btn_style)
        elif char in ["+", "-", "*", "/"]:
            # Các phép tính
            btn = tk.Button(frame, text=char, bg="#ff9500", command=lambda v=char: add_input(v), **btn_style)

        btn.grid(row=r, column=c, sticky="nsew", padx=5, pady=5)
for i in range(4):
    frame.columnconfigure(i, weight=1)

for i in range(5):
    frame.rowconfigure(i, weight=1)

root.mainloop()