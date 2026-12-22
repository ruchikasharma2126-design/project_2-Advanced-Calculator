import tkinter as tk
import math 

root = tk.Tk()
root.title("Advanced Scientific Calculator ")
root.geometry("400x550")
root.configure(bg="#20242c")

expression = ""

def press(value):
    global expression
    expression += str(value)
    display.delete(0, tk.END)
    display.insert(tk.END, expression)

def clear():
    global expression
    expression = ""
    display.delete(0, tk.END) 

def backspace():
    global expression 
    expression = expression[:-1]
    display.delete(0, tk.END)
    display.insert(tk.END, expression)

def calculator():
    global expression
    try:
        result = eval(expression, {"__builtins__": {}}, {"sqrt": math.sqrt,
        
        
        "sin": lambda x: math.sin(math.radians(x)),
        "cos": lambda x: math.cos(math.radians(x)),
        "tan": lambda x: math.tan(math.radians(x)),
        "log": math.log10,
        "pi": math.pi,
        "e": math.e
        })
        display.delete(0, tk.END)
        display.insert(tk.END, str(result))
        history.insert(tk.END, f"{expression} = {result}")
        expression = str(result)
    except Exception:
        display.delete(0, tk.END)
        display.insert(tk.END, "Error")
        expression = ""

title = tk.Label(
    root, text="SCIENTIFIC CALCULATOR",
    font=("Arial",17, "bold"),
    bg="#20242c", fg="white"
) 
title.pack(pady=15)   

display = tk.Entry(
    root, font=("Arial", 22),
    justify="right", bd=5
)
display.pack(fill="x", padx=15, pady=15, ipady=10)
history_label = tk.Label(
    root,
    text="CALCULATION HISTORY",
    font=("Arial", 12, "bold"),
    bg="#20242c",
    fg="white"
)
history_label.pack(pady=5)

history = tk.Listbox(
    root,
    height=5,
    font=("Arial", 11),
    bg="#394454",
    fg="white"
)
history.pack(fill="x", padx=15, pady=5)

     
buttons = [
    ["7", "8", "9", "/"],
    ["4", "5", "6", "*"],
    ["1", "2", "3", "-"],
    ["0", ".", "=", "+"],
    ["sqrt(", "sin(", "cos(", "tan("],
    ["log(", "pi","e", "DEL"],
    [")", "C"]
]
frame = tk.Frame(root, bg="#20242c") 
frame.pack(expand=True, fill="both", padx=10, pady=10) 

for r, row in enumerate(buttons):
    for c, text in enumerate(row):

        if text == "=":
            command = calculator
        elif text == "C":
            command = clear
        elif text == "DEL":
            command = backspace    
        else:
            command = lambda x=text: press(x) 

        button = tk.Button(
            frame, text=text,
            font=("Arial", 14, "bold"),
            bg="#394454", fg="white",
            command=command 
        )    

        button.grid(
            row=r, column=c,
            padx=4, pady=4,
            sticky="nsew"  
        )

for i in range(7):
    frame.rowconfigure(i, weight=1)  

for i in range(4):
    frame.columnconfigure(i, weight=1) 

root.mainloop()         
              




















