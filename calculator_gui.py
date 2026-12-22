import tkinter as tk
import math
import ast
print(ast.__file__,hasattr(ast, "Bin0p"))
import operator 
import re
angle_mode = "RAD"

#Main Window
root = tk.Tk()
root.title("Smart Calculator Suite")
root.geometry("450x900")
root.configure(bg="#20242c")
root.resizable(False, False)

memory = 0

#Calculator Display
display = tk.Entry(
    root,
    font=("Arial", 18),
    bg="#303642",
    fg="white",
    justify="right",
    bd=10
)
display.pack(fill="x", padx=15, pady=15)

#Mathametical Opeartions

operators = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow,
    ast.Mod: operator.mod,
    ast.USub: operator.neg,
    ast.UAdd: operator.pos
}

#Scientific Funtions

functions = {
    "sin": lambda x: math.sin(math.radians(x)) if angle_mode == "DEG" else math.sin(x),
    "cos": lambda x: math.cos(math.radians(x)) if angle_mode == "DEG" else math.cos(x),
    "tan": lambda x: math.tan(math.radians(x)) if angle_mode == "DEG" else math.tan(x),
    "sqrt": math.sqrt,
    "log": math.log10,
    "ln": math.log,
    "exp": math.exp,
    "factorial": math.factorial

}
# Safe Evaluation Funtion

def safe_eval(node):

    if isinstance(node, ast.Expression):
         return safe_eval(node.body)

    if isinstance(node, ast.Constant) and type(node.value) in (int, float):
        return node.value

    elif isinstance(node, ast.Bin0p) and type(node.op) in operators:
        return operators[type(node.op)](
            safe_eval(node.left),
            safe_eval(node.right)
        )

    if isinstance(node, ast.Unary0p) and type(node.op) in operators:
        return operators[type(node.op)](safe_eval(node.operand))

    elif isinstance(node, ast.Name):
        if node.id == "pi":
            return math.pi
        if node.id == "e":
            return math.e

        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name):
                name = node.func.id
                if name in functions and len(node.args) == 1:
                    return functions[name](safe_eval(node.args[0]))

        raise ValueError("Invalid expression")       

# Calculation Funtion

def calculate(event=None):

    try:
        expression = display.get().replace("^", "**")   

        allowed = {
            **functions,
            "pi": math.pi,
            "e": math.e
        }

        result = eval(expression, {"__builtins__":{}}, allowed)
        

        display.delete(0, tk.END)
        display.insert(tk.END, str(result))

        history.insert(tk.END, f"{expression} = {result}")

    except Exception as e:
        print("ERROR:", e)
        display.delete(0, tk.END)
        display.insert(tk.END, "ERROR")

# Basic Button Funtions

def press(value):
     current = display.get()
     display.delete(0, tk.END)
     display.insert(tk.END, current + str(value))

def clear():
     display.delete(0, tk.END)

def backspace():
     current = display.get()  
     display.delete(0, tk.END)   
     display.insert(0, current[:-1])

# Advanced Calculation Funtions

def percentage():
     press("/100")

def square():
     press("**2")

def cube():
     press("**3") 

def factorial():
     press("!")     

# Memory Funtions

def memory_add():
     global memory
     try:
          memory += float(display.get()) 
     except ValueError:
         pass

def memory_subtract():
     global memory
     try:
          memory -= float(display.get())  
     except ValueError:
         pass

def memory_recall():
     display.insert(tk.END, str(memory))

def memory_clear():
     global memory
     memory = 0


# History Selection 

history_frame = tk.Frame(root, bg="#20242c")  

history_label = tk.Label(
     history_frame,
     text="Calculation History",
     font=("Arial", 13, "bold"),
     bg="#20242c",
     fg="white"
)

history_label.pack()
history_frame.pack(fill="x", padx=10, pady=5)

history = tk.Listbox(
     history_frame,
     height=6,
     bg="#303642",
     fg="white",
     font=("Arial", 11)
)

history.pack(fill="x", padx=10, pady=5) 

# Copy Result

def copy_result():
     root.clipboard_clear()
     root.clipboard_append(display.get())  

# Keyboard Support

def keyboard_input(event):

     key = event.char

     if key in "0123456789.+-*/()^":
          press(key)

     elif event.keysym == "Return":
          calculate()   

     elif event.keysym == "BackSpace":
          backspace()    

     elif event.keysym == "Escape":
          clear()     
# Calculator Buttons

buttons = [
     ["MC", "MR", "M+", "M-"], 
     ["DEL", "C", "(", ")"],
       
     ["sin(", "cos(", "tan(", "log("],
     ["ln(", "sqrt(", "pi", "e"],
     ["x2", "x3", "exp", "%"],
     ["7", "8", "9", "/"],
     ["4", "5", "6", "*"],
     ["1", "2", "3", "-"],
     ["0", ".", "=", "+"],
     ["!", "^", "Copy", "Exit"],
     ["History", "Clear"]
]

frame = tk.Frame(root, bg="#20242c")
frame.pack(fill="both", expand=True, padx=10)

# Button Action Funtion
def button_action(value):

    if value == "C" or value =="Clear":
         clear()

    elif value == "DEL":
         backspace()   

    elif value == "=":
         calculate() 

    elif value == "Exit":
         root.destroy() 

    elif value == "Copy":
         copy_result()

    elif value == "MC":
         memory_clear() 

    elif value == "MR":
         memory_recall()  

    elif value == "M+":
         memory_add()  

    elif value == "M-":
         memory_subtract() 

    elif value == "History":
         history_frame.pack(fill="both", padx=10, pady=5) 

    elif value == "%":
         percentage()  

    elif value == "x2":
         square()  

    elif value == "x3":
         cube()   

    elif value == "sqrt(":
         press("sqrt(")

    elif value == "/":
         press("/")  

    elif value == "x":
         press("*")

    else:
         press(value)


# Create Calculator Buttons

for r, row in enumerate(buttons):
     for c, value in enumerate(row):

          btn = tk.Button(
               frame,
               text=value,
               font=("Aerial", 9, "bold"),
               bg="#394454",
               fg="white",
               activebackground="#52647d",
               command=lambda v=value: button_action(v)
            
          )

          btn.grid(
               row=r,
               column=c,
               padx=2,
               pady=1,
               sticky="nsew",
               ipadx=2,
               ipady=1
          )                                                                   

#Adjust Button Size

for i in range(11):
     frame.rowconfigure(i, weight=0)

for i in range(4):
     frame.columnconfigure(i, weight=1)

# Keyboard Binding

root.bind("<Key>", keyboard_input) 

# Run Calculator

root.mainloop()


      
    


