import tkinter as tk

class Calculator:
    def __init__(self, master):
        self.master = master
        self.master.title("Simple Calculator")

        self.result_var = tk.StringVar()

        # Entry widget to display the result
        self.result_entry = tk.Entry(
            master, textvariable=self.result_var,
            font=('Arial', 20), bd=10, insertwidth=2,
            width=14, borderwidth=4, justify='right'
        )
        self.result_entry.grid(row=0, column=0, columnspan=4)

        # Buttons layout
        buttons = [
            '7', '8', '9', '/',
            '4', '5', '6', '*',
            '1', '2', '3', '-',
            '0', 'C', '=', '+'
        ]

        row_val = 1
        col_val = 0

        for button in buttons:
            tk.Button(
                master, text=button, padx=20, pady=20,
                font=('Arial', 18),
                command=lambda b=button: self.on_button_click(b)
            ).grid(row=row_val, column=col_val)

            col_val += 1
            if col_val > 3:
                col_val = 0
                row_val += 1

    def on_button_click(self, char):
        if char == 'C':
            self.result_var.set('')
        elif char == '=':
            try:
                # Evaluate the expression
                result = eval(self.result_var.get())
                self.result_var.set(result)
            except Exception:
                self.result_var.set("Error")
        else:
            # Append the character to the current text
            current_text = self.result_var.get()
            self.result_var.set(current_text + char)

# Run the calculator
if __name__ == "__main__":
    root = tk.Tk()
    calculator = Calculator(root)
    root.mainloop()
