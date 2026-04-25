import tkinter as tk
from tkinter import messagebox
from sympy import sympify, solve, symbols
import math

# variable
x = symbols('x')

# Main App
class AdvancedCalculator:
    def __init__(self, root):
        self.root = root
        self.root.title("🔥 Advanced Scientific Calculator")
        self.root.geometry("900x550")
        self.root.config(bg="#1e1e2f")

        self.expression = ""

        # Display
        self.display = tk.Entry(root, font=("Arial", 20), bd=5, relief=tk.RIDGE, justify="right")
        self.display.pack(fill="both", ipadx=8, pady=10, padx=10)

        # Frames
        frame = tk.Frame(root, bg="#1e1e2f")
        frame.pack()

        button_frame = tk.Frame(frame, bg="#1e1e2f")
        button_frame.grid(row=0, column=0)

        history_frame = tk.Frame(frame, bg="#121212")
        history_frame.grid(row=0, column=1, padx=10)

        # History Panel
        tk.Label(history_frame, text="📜 History", fg="white", bg="#121212", font=("Arial", 14)).pack()
        self.history_box = tk.Text(history_frame, width=30, height=25, bg="#000", fg="#0f0")
        self.history_box.pack()

        # Buttons Layout
        buttons = [
            ('7', '8', '9', '/', 'sin'),
            ('4', '5', '6', '*', 'cos'),
            ('1', '2', '3', '-', 'tan'),
            ('0', '.', '^', '+', 'log'),
            ('(', ')', '√', 'π', 'e'),
            ('C', 'DEL', '=', 'solve', 'save')
        ]

        colors = ["#ff6b6b", "#6bc1ff", "#6bff95", "#ffd56b"]

        for i, row in enumerate(buttons):
            for j, btn in enumerate(row):
                color = colors[(i + j) % len(colors)]
                tk.Button(
                    button_frame,
                    text=btn,
                    width=6,
                    height=2,
                    font=("Arial", 12),
                    bg=color,
                    command=lambda b=btn: self.click(b)
                ).grid(row=i, column=j, padx=3, pady=3)

        # Keyboard binding
        root.bind("<Key>", self.key_input)

    # Button Click
    def click(self, value):
        if value == "=":
            self.calculate()
        elif value == "C":
            self.expression = ""
            self.update_display()
        elif value == "DEL":
            self.expression = self.expression[:-1]
            self.update_display()
        elif value == "√":
            self.expression += "sqrt("
        elif value == "π":
            self.expression += "pi"
        elif value == "e":
            self.expression += "E"
        elif value == "^":
            self.expression += "**"
        elif value == "solve":
            self.solve_equation()
        elif value == "save":
            self.save_history()
        else:
            self.expression += value
            self.update_display()

    # Keyboard input
    def key_input(self, event):
        key = event.char
        if key == "\r":
            self.calculate()
        elif key == "\x08":
            self.expression = self.expression[:-1]
        else:
            self.expression += key
        self.update_display()

    # Update display
    def update_display(self):
        self.display.delete(0, tk.END)
        self.display.insert(tk.END, self.expression)

    # Calculate result
    def calculate(self):
        try:
            result = eval(self.expression, {"__builtins__": None}, math.__dict__)
            self.history_box.insert(tk.END, f"{self.expression} = {result}\n")
            self.expression = str(result)
            self.update_display()
        except:
            messagebox.showerror("Error", "Invalid Expression")

    # Solve equation
    def solve_equation(self):
        try:
            eq = sympify(self.expression)
            result = solve(eq, x)
            self.history_box.insert(tk.END, f"{self.expression} = {result}\n")
            self.expression = str(result)
            self.update_display()
        except:
            messagebox.showerror("Error", "Invalid Equation")

    # Save history
    def save_history(self):
        with open("history.txt", "w") as file:
            file.write(self.history_box.get("1.0", tk.END))
        messagebox.showinfo("Saved", "History saved to file!")

# Run App
root = tk.Tk()
app = AdvancedCalculator(root)
root.mainloop()