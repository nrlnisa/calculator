import tkinter as tk
import math

# Functions
def press(key):
    entry_var.set(entry_var.get() + str(key))

def clear():
    entry_var.set("")

def calculate():
    try:
        # Replace ^ with ** for power
        expression = entry_var.get().replace('^', '**')
        result = str(eval(expression))
        entry_var.set(result)
    except:
        entry_var.set("Error")

def sqrt():
    try:
        result = str(math.sqrt(float(entry_var.get())))
        entry_var.set(result)
    except:
        entry_var.set("Error")

def square():
    try:
        result = str(float(entry_var.get())**2)
        entry_var.set(result)
    except:
        entry_var.set("Error")

# Main window
root = tk.Tk()
root.title("Advanced Calculator")
root.geometry("350x500")
root.configure(bg="#2f2f2f")  # Grey background

entry_var = tk.StringVar()

# Entry
entry = tk.Entry(root, textvariable=entry_var, font=("Arial", 24), bd=5, relief="sunken", justify="right", bg="#e6e6e6")
entry.pack(fill="both", ipadx=8, pady=10, padx=10)

# Button layout
buttons = [
    ['7','8','9','/','√'],
    ['4','5','6','*','x²'],
    ['1','2','3','-','^'],
    ['0','.','=','+','C']
]

# Create buttons
for r, row in enumerate(buttons):
    frame = tk.Frame(root, bg="#2f2f2f")
    frame.pack(expand=True, fill="both")
    for c, char in enumerate(row):
        if char == "=":
            b = tk.Button(frame, text=char, font=("Arial", 18), bg="#ffd700", command=calculate)
        elif char == "C":
            b = tk.Button(frame, text=char, font=("Arial", 18), bg="#ff4500", fg="white", command=clear)
        elif char == "√":
            b = tk.Button(frame, text=char, font=("Arial", 18), bg="#1e90ff", fg="white", command=sqrt)
        elif char == "x²":
            b = tk.Button(frame, text=char, font=("Arial", 18), bg="#1e90ff", fg="white", command=square)
        else:
            b = tk.Button(frame, text=char, font=("Arial", 18), bg="#87cefa", command=lambda ch=char: press(ch))
        b.pack(side="left", expand=True, fill="both")

root.mainloop()