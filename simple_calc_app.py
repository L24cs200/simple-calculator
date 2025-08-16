import tkinter as tk
from tkinter import ttk
import math

class SimpleCalculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Simple Calculator")
        self.root.geometry("350x500")
        self.root.resizable(False, False)
        self.root.configure(bg="#f0f0f0")
        
        # Calculator state
        self.current_number = ""
        self.previous_number = ""
        self.operation = ""
        self.should_reset = False
        
        # Create the interface
        self.create_widgets()
        
        # Bind keyboard events
        self.bind_keys()
        
    def create_widgets(self):
        """Create all the calculator widgets"""
        # Main frame
        main_frame = tk.Frame(self.root, bg="#f0f0f0")
        main_frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        # Display section
        self.create_display(main_frame)
        
        # Buttons section
        self.create_buttons(main_frame)
        
    def create_display(self, parent):
        """Create the calculator display"""
        # Display frame
        display_frame = tk.Frame(parent, bg="#ffffff", relief="raised", bd=2)
        display_frame.pack(fill="x", pady=(0, 20))
        
        # Expression display (smaller, for history)
        self.expression_var = tk.StringVar()
        self.expression_var.set("")
        expression_label = tk.Label(
            display_frame, 
            textvariable=self.expression_var,
            font=("Arial", 12),
            bg="#ffffff",
            fg="#888888",
            anchor="e",
            padx=15,
            pady=5
        )
        expression_label.pack(fill="x")
        
        # Result display (larger, for current number)
        self.result_var = tk.StringVar()
        self.result_var.set("0")
        result_label = tk.Label(
            display_frame, 
            textvariable=self.result_var,
            font=("Arial", 28, "bold"),
            bg="#ffffff",
            fg="#333333",
            anchor="e",
            padx=15,
            pady=10
        )
        result_label.pack(fill="x")
        
    def create_buttons(self, parent):
        """Create the calculator buttons"""
        # Buttons frame
        buttons_frame = tk.Frame(parent, bg="#f0f0f0")
        buttons_frame.pack(fill="both", expand=True)
        
        # Configure grid weights
        for i in range(5):
            buttons_frame.grid_rowconfigure(i, weight=1)
        for i in range(4):
            buttons_frame.grid_columnconfigure(i, weight=1)
        
        # Button definitions: (text, row, col, colspan, bg_color, fg_color, font_size)
        button_defs = [
            ("C", 0, 0, 1, "#ff6b6b", "white", 16),      # Clear
            ("±", 0, 1, 1, "#4ecdc4", "white", 16),      # Plus/minus
            ("%", 0, 2, 1, "#4ecdc4", "white", 16),      # Percentage
            ("÷", 0, 3, 1, "#ffa726", "white", 18),      # Division
            
            ("7", 1, 0, 1, "#ffffff", "#333333", 18),    # 7
            ("8", 1, 1, 1, "#ffffff", "#333333", 18),    # 8
            ("9", 1, 2, 1, "#ffffff", "#333333", 18),    # 9
            ("×", 1, 3, 1, "#ffa726", "white", 18),      # Multiplication
            
            ("4", 2, 0, 1, "#ffffff", "#333333", 18),    # 4
            ("5", 2, 1, 1, "#ffffff", "#333333", 18),    # 5
            ("6", 2, 2, 1, "#ffffff", "#333333", 18),    # 6
            ("-", 2, 3, 1, "#ffa726", "white", 18),      # Subtraction
            
            ("1", 3, 0, 1, "#ffffff", "#333333", 18),    # 1
            ("2", 3, 1, 1, "#ffffff", "#333333", 18),    # 2
            ("3", 3, 2, 1, "#ffffff", "#333333", 18),    # 3
            ("+", 3, 3, 1, "#ffa726", "white", 18),      # Addition
            
            ("0", 4, 0, 2, "#ffffff", "#333333", 18),    # 0 (spans 2 columns)
            (".", 4, 2, 1, "#ffffff", "#333333", 18),    # Decimal point
            ("=", 4, 3, 1, "#ffa726", "white", 18),      # Equals
        ]
        
        # Create buttons
        for text, row, col, colspan, bg_color, fg_color, font_size in button_defs:
            btn = tk.Button(
                buttons_frame,
                text=text,
                font=("Arial", font_size, "bold"),
                bg=bg_color,
                fg=fg_color,
                relief="flat",
                borderwidth=0,
                command=lambda t=text: self.button_click(t)
            )
            btn.grid(row=row, column=col, columnspan=colspan, sticky="nsew", padx=3, pady=3)
            
            # Bind hover effects
            btn.bind("<Enter>", lambda e, b=btn: self.on_hover_enter(b))
            btn.bind("<Leave>", lambda e, b=btn, c=bg_color: self.on_hover_leave(b, c))
    
    def on_hover_enter(self, button):
        """Darken button on hover"""
        current_bg = button.cget("bg")
        if current_bg == "#ffffff":
            button.configure(bg="#f0f0f0")
        elif current_bg == "#ffa726":
            button.configure(bg="#ff9800")
        elif current_bg == "#4ecdc4":
            button.configure(bg="#26a69a")
        elif current_bg == "#ff6b6b":
            button.configure(bg="#ef5350")
    
    def on_hover_leave(self, button, original_color):
        """Restore original button color"""
        button.configure(bg=original_color)
    
    def button_click(self, button_text):
        """Handle button clicks"""
        if button_text.isdigit() or button_text == ".":
            self.handle_number(button_text)
        elif button_text in ["+", "-", "×", "÷"]:
            self.handle_operator(button_text)
        elif button_text == "=":
            self.calculate()
        elif button_text == "C":
            self.clear()
        elif button_text == "±":
            self.toggle_sign()
        elif button_text == "%":
            self.percentage()
    
    def handle_number(self, number):
        """Handle number input"""
        if self.should_reset:
            self.current_number = ""
            self.should_reset = False
        
        if number == "." and "." in self.current_number:
            return  # Don't allow multiple decimal points
        
        self.current_number += number
        self.update_display()
    
    def handle_operator(self, operator):
        """Handle operator input"""
        if self.current_number:
            if self.previous_number and self.operation:
                self.calculate()
            
            self.previous_number = self.current_number
            self.operation = operator
            self.current_number = ""
            self.update_expression()
    
    def calculate(self):
        """Perform calculation"""
        if not self.previous_number or not self.operation or not self.current_number:
            return
        
        try:
            prev = float(self.previous_number)
            curr = float(self.current_number)
            
            if self.operation == "+":
                result = prev + curr
            elif self.operation == "-":
                result = prev - curr
            elif self.operation == "×":
                result = prev * curr
            elif self.operation == "÷":
                if curr == 0:
                    self.result_var.set("Error")
                    return
                result = prev / curr
            
            # Format result
            if result.is_integer():
                result = int(result)
            else:
                result = round(result, 10)  # Remove floating point precision issues
            
            self.result_var.set(str(result))
            self.expression_var.set(f"{self.previous_number} {self.operation} {self.current_number} = {result}")
            
            self.previous_number = str(result)
            self.current_number = ""
            self.operation = ""
            self.should_reset = True
            
        except ValueError:
            self.result_var.set("Error")
    
    def clear(self):
        """Clear calculator state"""
        self.current_number = ""
        self.previous_number = ""
        self.operation = ""
        self.should_reset = False
        self.result_var.set("0")
        self.expression_var.set("")
    
    def toggle_sign(self):
        """Toggle between positive and negative"""
        if self.current_number and self.current_number != "0":
            if self.current_number.startswith("-"):
                self.current_number = self.current_number[1:]
            else:
                self.current_number = "-" + self.current_number
            self.update_display()
    
    def percentage(self):
        """Convert to percentage"""
        if self.current_number:
            try:
                value = float(self.current_number)
                result = value / 100
                if result.is_integer():
                    result = int(result)
                self.current_number = str(result)
                self.update_display()
            except ValueError:
                pass
    
    def update_display(self):
        """Update the result display"""
        if self.current_number:
            self.result_var.set(self.current_number)
        else:
            self.result_var.set("0")
    
    def update_expression(self):
        """Update the expression display"""
        if self.previous_number and self.operation:
            self.expression_var.set(f"{self.previous_number} {self.operation}")
    
    def bind_keys(self):
        """Bind keyboard events"""
        self.root.bind("<Key>", self.on_key_press)
        self.root.focus_set()
    
    def on_key_press(self, event):
        """Handle keyboard input"""
        key = event.char
        
        if key.isdigit() or key == ".":
            self.handle_number(key)
        elif key in ["+", "-"]:
            self.handle_operator(key)
        elif key == "*":
            self.handle_operator("×")
        elif key == "/":
            self.handle_operator("÷")
        elif key == "\r" or key == "\n":  # Enter key
            self.calculate()
        elif key == "\x1b":  # Escape key
            self.clear()

def main():
    root = tk.Tk()
    app = SimpleCalculator(root)
    root.mainloop()

if __name__ == "__main__":
    main()
