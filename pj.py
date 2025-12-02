import math
from abc import ABC, abstractmethod
import customtkinter as ctk
import re
from tkinter import messagebox

class MainConstruction(ABC):
    def __init__(self):
        self.window = ctk.CTk()
        self.window.title("Multi-functional Calculator")
        self.window.geometry("590x560+400+100")
        self.window.configure(bg='#F0E6EF')
        self.window.resizable(False, False)
    @abstractmethod
    def go_home(self):
        pass
    def run(self):
        self.window.mainloop()
    
class Pages(MainConstruction):
    def __init__(self):
        super().__init__()

        # Configure grid weights
        for i in range(3):
            self.window.columnconfigure(i, weight=1,uniform="column")
        for i in range(5):
            self.window.rowconfigure(i, weight=1,uniform="row")

        # Create Buttons for Calculator Modes
        btn1 = ctk.CTkButton(self.window, text="Basic Calculator", fg_color="#5780c0", text_color="white", command=self.open_basic_calculator)
        btn1.grid(row=0, column=0,columnspan=3, padx=(200,200), pady=20, sticky="senw")

        btn2 = ctk.CTkButton(
            self.window, 
            text="Factoring Calculator", 
            fg_color="#5780c0", 
            text_color="white", 
            command=self.open_factoring_calculator
        )
        btn2.grid(row=1, column=0, columnspan=3, padx=(200,200), pady=20, sticky="senw")

        btn3 = ctk.CTkButton(
            self.window, 
            text="Scientific Calculator", 
            fg_color="#5780c0", 
            text_color="white", 
            command=self.open_scientific_calculator
        )
        btn3.grid(row=2, column=0, columnspan=3, padx=(200,200), pady=20, sticky="senw")

        btn4 = ctk.CTkButton(
            self.window, 
            text="Graphing Calculator", 
            fg_color="#5780c0", 
            text_color="white", 
            command=self.open_graphing_calculator
        )
        btn4.grid(row=3, column=0, columnspan=3, padx=(200,200), pady=20, sticky="senw")

        btn5 = ctk.CTkButton(
            self.window, 
            text="Matrix Calculator", 
            fg_color="#5780c0", 
            text_color="white", 
            command=self.open_matrix_calculator
        )
        btn5.grid(row=4, column=0, columnspan=3, padx=(200,200), pady=20, sticky="senw")

    def open_basic_calculator(self):
        self.window.destroy()
        BasicCalculator().run()

    def open_factoring_calculator(self):
        self.window.destroy()
        FactoringCalculator().run()

    def open_scientific_calculator(self):
        self.window.destroy()
        ScientificCalculator().run()

    def open_graphing_calculator(self):
        self.window.destroy()
        GraphingCalculator().run()

    def open_matrix_calculator(self):
        self.window.destroy()
        MatrixCalculator().run()

    def go_home(self):
        pass
    def run(self):
        self.window.mainloop()

class BasicCalculator(MainConstruction):
    def __init__(self):
        super().__init__()
        self.create_widgets()

    def create_widgets(self):
        # Create entry widget
        self.entry = ctk.CTkEntry(self.window, font=("Helvetica", 30), width=30)
        self.entry.pack(fill=ctk.BOTH, expand=False, padx=10, pady=10)

        # Create calculator buttons
        self.create_buttons()
        
        # Add Home Button - moved here from create_buttons
        home_button = ctk.CTkButton(
            self.window, 
            text="Home", 
            command=self.go_home, 
            fg_color="#050C9C", 
            text_color="white"
        )
        home_button.pack(pady=10)

    def create_buttons(self):
        button_frame = ctk.CTkFrame(self.window)
        button_frame.pack(expand=True, fill="both")

        buttons = [
            "7", "8", "9", "/",
            "4", "5", "6", "*",
            "1", "2", "3", "-",
            "C", "0", "=", "+"
        ]

        row, col = 1, 0
        for button_text in buttons:
            if button_text == "=":
                button = ctk.CTkButton(
                    button_frame, 
                    text=button_text, 
                    fg_color="#3572EF", 
                    text_color="white",
                    command=lambda x=button_text: self.handle_button(x)
                )
            else:
                button = ctk.CTkButton(
                    button_frame, 
                    text=button_text, 
                    fg_color="#5780c0", 
                    text_color="white",
                    command=lambda x=button_text: self.handle_button(x)
                )
            button.grid(row=row, column=col, padx=10, pady=10, sticky="nsew")
            
            button_frame.grid_columnconfigure(col, weight=1)
            button_frame.grid_rowconfigure(row, weight=1)
            
            col += 1
            if col > 3:
                col = 0
                row += 1

    def handle_button(self, text):
        if text == "=":
            try:
                result = eval(self.entry.get())
                self.entry.delete(0, ctk.END)
                self.entry.insert(ctk.END, str(result))
            except Exception as e:
                messagebox.showerror("Error", "Invalid expression. Please check your input.")
                self.entry.delete(0, ctk.END)
                self.entry.insert(ctk.END, "Error")
        elif text == "C":
            self.entry.delete(0, ctk.END)
        else:
            self.entry.insert(ctk.END, text)

    def go_home(self):
        """Return to the main page."""
        self.window.destroy()  # Destroy the current Toplevel window
        Pages().run()  # Show the main window again

class FactoringCalculator(MainConstruction):
    def __init__(self):
        super().__init__()
        self.create_widgets()

    def create_widgets(self):
        # Create main frame
        main_frame = ctk.CTkFrame(self.window, fg_color="transparent")
        main_frame.pack(expand=True, fill="both", padx=20, pady=20)

        # Title
        title_label = ctk.CTkLabel(
            main_frame,
            text="Factoring Calculator",
            font=("Helvetica", 24)
        )
        title_label.pack(pady=10)

        # Input frame
        input_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
        input_frame.pack(expand=True, fill="both", padx=20)

        # Coefficient a
        self.label_a = ctk.CTkLabel(
            input_frame,
            text="Enter coefficient a:",
            font=("Helvetica", 16)
        )
        self.label_a.pack(pady=5)
        
        self.entry_a = ctk.CTkEntry(
            input_frame,
            font=("Helvetica", 16),
            width=200
        )
        self.entry_a.pack(pady=5)

        # Coefficient b
        self.label_b = ctk.CTkLabel(
            input_frame,
            text="Enter coefficient b:",
            font=("Helvetica", 16)
        )
        self.label_b.pack(pady=5)
        
        self.entry_b = ctk.CTkEntry(
            input_frame,
            font=("Helvetica", 16),
            width=200
        )
        self.entry_b.pack(pady=5)

        # Coefficient c
        self.label_c = ctk.CTkLabel(
            input_frame,
            text="Enter coefficient c:",
            font=("Helvetica", 16)
        )
        self.label_c.pack(pady=5)
        
        self.entry_c = ctk.CTkEntry(
            input_frame,
            font=("Helvetica", 16),
            width=200
        )
        self.entry_c.pack(pady=5)
        
        # Clear button
        self.clearbutton = ctk.CTkButton(
            input_frame,
            text="Clear",
            command=self.clear,
            fg_color="#5780c0",
            text_color="white",
            width=200
        )
        self.clearbutton.pack(pady=10)

        # Result label - moved here, now below clear button
        self.result_label = ctk.CTkLabel(
            input_frame,
            text="",
            font=("Helvetica", 16),
            text_color="#FF0000"
        )
        self.result_label.pack(pady=10)

        # Button frame
        button_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
        button_frame.pack(pady=10)

        # Solve button
        solve_button = ctk.CTkButton(
            button_frame,
            text="Solve",
            command=self.solve,
            fg_color="#5780c0",
            text_color="white",
            width=200
        )
        solve_button.pack(pady=10)

        # Home button
        home_button = ctk.CTkButton(
            button_frame,
            text="Home",
            command=self.go_home,
            fg_color="#050C9C",
            text_color="white",
            width=200
        )
        home_button.pack(pady=10)

    def solve(self):
        try:
            a = float(self.entry_a.get())
            b = float(self.entry_b.get())
            c = float(self.entry_c.get())
            
            if a == 0:
                messagebox.showerror("Error", "Coefficient 'a' cannot be zero in a quadratic equation.")
                self.result_label.configure(text="Invalid Input")
                return
                
            d = b**2 - 4*a*c
            
            if d < 0:
                self.result_label.configure(text="No Real Roots")
            elif d == 0:
                root = -b / (2*a)
                self.result_label.configure(text=f"Root: {root:.2f}")
            else:
                root1 = (-b + math.sqrt(d)) / (2*a)
                root2 = (-b - math.sqrt(d)) / (2*a)
                self.result_label.configure(text=f"Roots: {root1:.2f}, {root2:.2f}")
        except ValueError:
            messagebox.showerror("Error", "Invalid input. Please enter numeric values only.")
            self.result_label.configure(text="Invalid Input")

    def clear(self):
        self.entry_a.delete(0, ctk.END)
        self.entry_b.delete(0, ctk.END)
        self.entry_c.delete(0, ctk.END)
        self.result_label.configure(text="")

    def go_home(self):
        """Return to the main page."""
        self.window.destroy()
        Pages().run()

class ScientificCalculator(MainConstruction):
    def __init__(self):
        super().__init__()
        
        # Defining these arrays
        self.standardCalcCharacters = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9', '+', '-', '*', '/', '.', '(', ')']
        self.operatorCharacters = ['+', '-', '*', '/', '=', 'x!', '%', 'Exp']
        
        self.operator = []
        self.operatorDisplay = []
        self.oldBtnValue = ''
        self.oldBtnValueForDisplay = ''
        self.answer = ''
        
        self.create_widgets()

    def create_widgets(self):
        # Main frame
        main_frame = ctk.CTkFrame(self.window, fg_color="transparent")
        main_frame.pack(expand=True, fill="both", padx=20, pady=20)
        
        # Display
        self.txtDisplay = ctk.CTkEntry(
            main_frame, 
            font=("Helvetica", 30),
            justify='right',
            height=50
        )
        self.txtDisplay.pack(fill="x", padx=10, pady=10)
        self.txtDisplay.insert(0, "0")

        # Button frame
        button_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
        button_frame.pack(expand=True, fill="both", padx=10, pady=10)

        # Configure grid
        for i in range(7):
            button_frame.columnconfigure(i, weight=1, uniform="col")
        for i in range(6):
            button_frame.rowconfigure(i, weight=1, uniform="row")

        # Define buttons
        self.allcharacters = [
            "C", "CE", "√", "+", "π", "cos", "tan",
            "7", "8", "9", "-", "sin", "e", "mod",
            "4", "5", "6", "*", "x!", "log10", "log",
            "1", "2", "3", "/", "%", "(", ")",
            "0", ".", "acos", "asin", "=", "Exp"
        ]

        # Create buttons
        for i, char in enumerate(self.allcharacters):
            row = (i // 7) + 1
            col = i % 7 
            
            if char == "=":
                btn = ctk.CTkButton(
                    button_frame,
                    text=char,
                    command=lambda x=char: self.btn_click_func(x),
                    fg_color="#3572EF",
                    text_color="white",
                    width=70,
                    height=40
                )
            else:
                btn = ctk.CTkButton(
                    button_frame,
                    text=char,
                    command=lambda x=char: self.btn_click_func(x),
                    fg_color="#5780c0",
                    text_color="white",
                    width=70,
                    height=40
                )
            btn.grid(row=row, column=col, padx=2, pady=2, sticky="nsew")

        # Home button
        home_button = ctk.CTkButton(
            button_frame,
            text="Home",
            command=self.go_home,
            fg_color="#050C9C",
            text_color="white",
            width=70,
            height=40
        )
        home_button.grid(row=6, column=6, padx=2, pady=2, sticky="nsew")

    def btn_click_func(self, btnValue):
        try:
            operatorStr = ''.join(self.operator)

            # Reset if a new operation follows "="
            if self.oldBtnValue == "=" and btnValue in self.operatorCharacters:
                self.operator = [self.answer]
                self.operatorDisplay = [self.answer]

            if self.oldBtnValue == "=" and btnValue not in self.operatorCharacters:
                self.operatorDisplay = []

            # Handle standard characters
            if btnValue in self.standardCalcCharacters:
                self.oldBtnValue = btnValue
                self.operator.append(btnValue)
                self.operatorDisplay.append(btnValue)

            # Handling scientific operations
            elif btnValue == '√':
                self._handle_math_operation('math.sqrt(', '√(')
            elif btnValue == 'cos':
                self._handle_trig_operation('math.cos(math.radians(', 'cos(')
            elif btnValue == 'sin':
                self._handle_trig_operation('math.sin(math.radians(', 'sin(')
            elif btnValue == 'tan':
                self._handle_trig_operation('math.tan(math.radians(', 'tan(')
            elif btnValue == 'asin':
                self._handle_inverse_trig_operation('math.degrees(math.asin(', 'asin(')
            elif btnValue == 'acos':
                self._handle_inverse_trig_operation('math.degrees(math.acos(', 'acos(')
            elif btnValue == 'π':
                self._handle_constant_operation('math.pi', 'π')
            elif btnValue == 'e':
                self._handle_constant_operation('math.e', 'e')
            elif btnValue == 'log10':
                self._handle_math_operation('math.log10(', 'log10(')
            elif btnValue == 'log':
                self._handle_math_operation('math.log(', 'log(')
            elif btnValue == 'Exp':
                self.operator.append('**')
                self.operatorDisplay.append('^')
            elif btnValue == 'x!':
                self._handle_factorial()
            elif btnValue == '%':
                self._handle_percentage()
            elif btnValue == 'mod':
                self.operator.append('%')
                self.operatorDisplay.append('%')
            elif btnValue == '(':
                self.operator.append('(')
                self.operatorDisplay.append('(')
            elif btnValue == ')':
                self.operator.append(')')
                self.operatorDisplay.append(')')
            elif btnValue == '=':
                self._calculate_result()
            elif btnValue == 'C':
                self._handle_clear()
            elif btnValue == 'CE':
                self.operator = []
                self.operatorDisplay = []
                self.txtDisplay.delete(0, ctk.END)
                self.txtDisplay.insert(0, "0")

            # Update display
            if btnValue != 'CE':
                self.txtDisplay.delete(0, ctk.END)
                self.txtDisplay.insert(0, ''.join(self.operatorDisplay) if self.operatorDisplay else "0")

        except Exception as e:
            self.operatorDisplay = ["Error"]
            self.operator = []
            self.txtDisplay.delete(0, ctk.END)
            self.txtDisplay.insert(0, "Error")

    # Keep all the helper methods (_handle_math_operation, _handle_constant_operation, etc.)
    # but change the go_home method:

    def go_home(self):
        """Return to the main page."""
        self.window.destroy()
        Pages().run()

    def _handle_math_operation(self, operator_str, display_str):
        """Handle mathematical operations like sqrt, sin, cos, etc."""
        self.oldBtnValue = operator_str
        self.operator.append(operator_str)
        self.operatorDisplay.append(display_str)

    def _handle_constant_operation(self, operator_str, display_str):
        """Handle constants like π and e"""
        self.oldBtnValue = operator_str
        self.operator.append(operator_str)
        self.operatorDisplay.append(display_str)

    def _handle_factorial(self):
        """Handle factorial operation"""
        try:
            expression = ''.join(self.operator)
            # Add the factorial operator to the expression
            self.operator.append('!')
            self.operatorDisplay.append('!')
        except:
            self.operator = ["Error"]
            self.operatorDisplay = ["Error"]

    def _handle_percentage(self):
        """Handle percentage operation by appending % operator"""
        self.operator.append('*0.01')  # Convert % to decimal for calculation
        self.operatorDisplay.append('%')  # Show % symbol in display

    def _handle_clear(self):
        """Handle clear operation"""
        if len(self.operator) > 0:
            self.operator.pop()
            self.operatorDisplay.pop()
        if len(self.operator) == 0:
            self.operator = []
            self.operatorDisplay = []

    def _handle_trig_operation(self, operator_str, display_str):
        """Handle trigonometric operations (sin, cos, tan)"""
        self.oldBtnValue = operator_str
        self.operator.append(operator_str)
        self.operatorDisplay.append(display_str)

    def _handle_inverse_trig_operation(self, operator_str, display_str):
        """Handle inverse trigonometric operations (asin, acos)"""
        self.oldBtnValue = operator_str
        self.operator.append(operator_str)
        self.operatorDisplay.append(display_str)

    def _calculate_result(self):
        """Calculate the final result"""
        try:
            # Join the operator list to create the expression
            expression = ''.join(self.operator)
            
            # Handle empty expression
            if not expression:
                return
            
            # Handle factorial calculations
            if '!' in expression:
                # Use regex to find numbers before !
                parts = re.split(r'(!)', expression)
                for i in range(len(parts)):
                    if i < len(parts) - 1 and parts[i+1] == '!':
                        # Calculate the value before factorial
                        num = eval(parts[i])
                        if not float(num).is_integer() or float(num) < 0:
                            raise ValueError("Factorial only works with positive integers")
                        # Replace with factorial result
                        parts[i] = str(math.factorial(int(num)))
                        parts[i+1] = ''  # Remove the ! symbol
                expression = ''.join(parts)
            
            # Rest of your existing _calculate_result code...
            # Add missing parentheses for trig functions
            if any(trig in expression for trig in ['sin', 'cos', 'tan', 'asin', 'acos']):
                if expression.count('(') > expression.count(')'):
                    expression += ')'
            
            # Evaluate the final expression
            result = eval(expression)
            
            # Check domain for inverse trig functions after evaluation
            if 'asin' in expression or 'acos' in expression:
                match = re.search(r'a(?:sin|cos)\((.*?)\)', expression)
                if match:
                    inner_value = eval(match.group(1))
                    if inner_value > 1 or inner_value < -1:
                        raise ValueError("Domain error: inverse trig input must be between -1 and 1")
            
            self.answer = str(result)
            
            # Round the result for better display
            try:
                float_answer = float(self.answer)
                if float_answer.is_integer():
                    self.answer = str(int(float_answer))
                else:
                    self.answer = f"{float_answer:.6f}".rstrip('0').rstrip('.')
            except:
                pass
            
            # Update display
            self.operator = [self.answer]
            self.operatorDisplay = [self.answer]
            self.oldBtnValue = "="
            
        except ValueError as e:
            messagebox.showerror("Error", str(e))
            self.operator = ["Error"]
            self.operatorDisplay = ["Error"]
            self.answer = "Error"
        except Exception as e:
            messagebox.showerror("Error", "Invalid expression")
            self.operator = ["Error"]
            self.operatorDisplay = ["Error"]
            self.answer = "Error"

class GraphingCalculator(MainConstruction):
    def __init__(self):
        super().__init__()
        self.create_widgets()

    def create_widgets(self):
        # Main frame
        main_frame = ctk.CTkFrame(self.window, fg_color="transparent")
        main_frame.pack(expand=True, fill="both", padx=20, pady=20)

        # Instruction label
        self.instruction_label = ctk.CTkLabel(
            main_frame, 
            text="Enter an equation (e.g., sin(x), cos(2*x + 3), x**2 + 5*x - 3)", 
            font=("Helvetica", 12)
        )
        self.instruction_label.pack(pady=5)

        # Entry widget for the function
        self.equation_entry = ctk.CTkEntry(
            main_frame, 
            font=("Helvetica", 16), 
            width=400
        )
        self.equation_entry.pack(pady=10)

        # Frame for buttons
        button_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
        button_frame.pack(pady=10)

        # Configure button grid
        button_frame.columnconfigure(0, weight=1, uniform="col")
        button_frame.columnconfigure(1, weight=1, uniform="col")
        button_frame.columnconfigure(2, weight=1, uniform="col")

        # Plot button
        self.plot_button = ctk.CTkButton(
            button_frame, 
            text="Plot", 
            command=self.plot_graph,
            fg_color="#5780c0",
            text_color="white",
            width=100
        )
        self.plot_button.grid(row=0, column=0, padx=5, pady=5)

        # Clear button
        self.clear_button = ctk.CTkButton(
            button_frame, 
            text="Clear", 
            command=self.clear_graph,
            fg_color="#5780c0",
            text_color="white",
            width=100
        )
        self.clear_button.grid(row=0, column=1, padx=5, pady=5)

        # Home button - now in the grid
        self.home_button = ctk.CTkButton(
            button_frame,
            text="Home",
            command=self.go_home,
            fg_color="#050C9C",
            text_color="white",
            width=100
        )
        self.home_button.grid(row=0, column=2, padx=5, pady=5)

        # Error label - moved here before canvas
        self.error_label = ctk.CTkLabel(
            main_frame,  # Changed parent to main_frame
            text="",
            font=("Helvetica", 14, "bold"),
            text_color="#FF0000",
            fg_color="#FFE6E6",  # Light red background
            corner_radius=8
        )
        self.error_label.pack(pady=5)

        # Canvas frame
        canvas_frame = ctk.CTkFrame(main_frame)
        canvas_frame.pack(expand=True, fill="both", pady=10)

        # Canvas for plotting
        self.canvas = ctk.CTkCanvas(
            canvas_frame, 
            bg='white', 
            width=500, 
            height=500
        )
        self.canvas.pack(expand=True, fill="both", padx=20, pady=10)

        # Bind resize event
        self.canvas.bind("<Configure>", self.on_resize)
        # Initial draw of axes
        self.draw_axes()

    def on_resize(self, event):
        self.draw_axes()
        self.plot_graph()

    def draw_axes(self):
        self.canvas.delete("axes")
        canvas_width = self.canvas.winfo_width()
        canvas_height = self.canvas.winfo_height()
        center_x = canvas_width // 2
        center_y = canvas_height // 2
        scale = canvas_width / 20

        # Draw axes
        self.canvas.create_line(center_x, 0, center_x, canvas_height, fill='black', tags="axes")
        self.canvas.create_line(0, center_y, canvas_width, center_y, fill='black', tags="axes")

        # Draw ticks and labels
        for i in range(-10, 11):
            # X-axis ticks and labels
            x_pos = center_x + i * scale
            self.canvas.create_line(x_pos, center_y-5, x_pos, center_y+5, fill='black', tags="axes")
            self.canvas.create_text(x_pos, center_y+15, text=str(i), tags="axes")

            # Y-axis ticks and labels
            y_pos = center_y - i * scale
            self.canvas.create_line(center_x-5, y_pos, center_x+5, y_pos, fill='black', tags="axes")
            self.canvas.create_text(center_x-15, y_pos, text=str(i), tags="axes")

    def plot_graph(self):
        if not self.equation_entry.get():
            return
            
        self.canvas.delete("graph")
        self.error_label.configure(text="")  # Clear previous error message
        equation = self.equation_entry.get()
        
        # Basic input validation
        if not 'x' in equation:
            self.error_label.configure(
                text="Invalid equation. Equation must contain variable 'x'",
                fg_color="#FFE6E6"
            )
            return
            
        canvas_width = self.canvas.winfo_width()
        canvas_height = self.canvas.winfo_height()
        center_x = canvas_width // 2
        center_y = canvas_height // 2
        scale = canvas_width / 20

        allowed_functions = {
            "sin": math.sin,
            "cos": math.cos,
            "tan": math.tan,
            "exp": math.exp,
            "log": math.log,
            "sqrt": math.sqrt,
            "pi": math.pi,
            "e": math.e,
        }

        try:
            prev_x = None
            prev_y = None
            
            # Test the equation first with a sample value
            x = 0
            try:
                eval(equation, {"__builtins__": None}, {**allowed_functions, "x": x})
            except:
                self.error_label.configure(
                    text="Invalid equation format. Please check your input.",
                    fg_color="#FFE6E6"
                )
                return
            
            for pixel_x in range(-center_x, center_x):
                x = pixel_x / scale
                try:
                    y = eval(equation, {"__builtins__": None}, {**allowed_functions, "x": x})
                    y_pixel = center_y - y * scale
                    
                    if -center_y <= y_pixel <= canvas_height:
                        if prev_x is not None and prev_y is not None:
                            self.canvas.create_line(
                                prev_x, prev_y,
                                center_x + pixel_x, y_pixel,
                                fill='blue',
                                tags="graph"
                            )
                        prev_x = center_x + pixel_x
                        prev_y = y_pixel
                        
                except Exception:
                    prev_x = None
                    prev_y = None
                    
        except Exception as e:
            self.error_label.configure(
                text="Invalid equation. Please check your input.",
                fg_color="#FFE6E6"
            )

    def clear_graph(self):
        self.equation_entry.delete(0, ctk.END)
        self.canvas.delete("graph")
        self.error_label.configure(text="")  # Clear error message
        self.draw_axes()

    def go_home(self):
        self.window.destroy()
        Pages().run()


class Matrix:
    def __init__(self, matrix):
        self.matrix = matrix

    def add(self, other):
        if len(self.matrix) != len(other.matrix) or len(self.matrix[0]) != len(other.matrix[0]):
            raise ValueError("Matrices must have the same dimensions for addition.")
        result = [[self.matrix[i][j] + other.matrix[i][j] for j in range(len(self.matrix[0]))] for i in range(len(self.matrix))]
        return Matrix(result)

    def multiply(self, other):
        if len(self.matrix[0]) != len(other.matrix):
            raise ValueError("Number of columns of the first matrix must equal the number of rows of the second matrix.")
        result = [[sum(self.matrix[i][k] * other.matrix[k][j] for k in range(len(other.matrix))) for j in range(len(other.matrix[0]))] for i in range(len(self.matrix))]
        return Matrix(result)
    def scalar_multiply(self, scalar):
        result = [[self.matrix[i][j] * scalar for j in range(len(self.matrix[0]))] for i in range(len(self.matrix))]
        return Matrix(result)

    def transpose(self):
        result = [[self.matrix[j][i] for j in range(len(self.matrix))] for i in range(len(self.matrix[0]))]
        return Matrix(result)

    def determinant(self):
        if len(self.matrix) != len(self.matrix[0]):
            raise ValueError("Determinant can only be calculated for square matrices.")
        
        if len(self.matrix) == 2:
            return self.matrix[0][0] * self.matrix[1][1] - self.matrix[0][1] * self.matrix[1][0]

        det = 0
        for c in range(len(self.matrix)):
            det += ((-1) ** c) * self.matrix[0][c] * self._minor(0, c).determinant()
        return det

    def _minor(self, i, j):
        return Matrix([row[:j] + row[j + 1:] for row in (self.matrix[:i] + self.matrix[i + 1:])])

    def __str__(self):
        return "\n".join(["\t".join(map(str, row)) for row in self.matrix])


# Matrix Calculator
class MatrixCalculator(MainConstruction):
    def __init__(self):
        super().__init__()
        self.create_widgets()

    def create_widgets(self):
        # Main frame with scrollable capability
        main_frame = ctk.CTkScrollableFrame(
            self.window, 
            fg_color="transparent",
            height=500  # Set a fixed height
        )
        main_frame.pack(expand=True, fill="both", padx=20, pady=20)

        # Matrix 1 input
        ctk.CTkLabel(main_frame, text="Matrix 1 (rows separated by commas):", font=("Helvetica", 12)).pack(pady=2)
        self.entry1 = ctk.CTkEntry(main_frame, width=400)
        self.entry1.pack(pady=2)

        # Matrix 2 input
        ctk.CTkLabel(main_frame, text="Matrix 2 (rows separated by commas):", font=("Helvetica", 12)).pack(pady=2)
        self.entry2 = ctk.CTkEntry(main_frame, width=400)
        self.entry2.pack(pady=2)

        # Scalar input
        ctk.CTkLabel(main_frame, text="Enter Scalar value:", font=("Helvetica", 12)).pack(pady=2)
        self.scalar_entry = ctk.CTkEntry(main_frame, width=400)
        self.scalar_entry.pack(pady=2)

        # Button frames
        button_frame1 = ctk.CTkFrame(main_frame, fg_color="transparent")
        button_frame1.pack(pady=5)
        button_frame2 = ctk.CTkFrame(main_frame, fg_color="transparent")
        button_frame2.pack(pady=5)

        # First row of buttons
        add_button = ctk.CTkButton(
            button_frame1, 
            text="Add Matrices", 
            command=self.add_matrices,
            fg_color="#5780c0",
            text_color="white",
            width=120
        )
        add_button.grid(row=0, column=0, padx=5, pady=2)

        multiply_button = ctk.CTkButton(
            button_frame1, 
            text="Multiply Matrices", 
            command=self.multiply_matrices,
            fg_color="#5780c0",
            text_color="white",
            width=120
        )
        multiply_button.grid(row=0, column=1, padx=5, pady=2)

        scalar_multiply_button = ctk.CTkButton(
            button_frame1, 
            text="Scalar Multiply", 
            command=self.scalar_multiply,
            fg_color="#5780c0",
            text_color="white",
            width=120
        )
        scalar_multiply_button.grid(row=0, column=2, padx=5, pady=2)

        # Second row of buttons
        transpose_button = ctk.CTkButton(
            button_frame2, 
            text="Transpose Matrix", 
            command=self.transpose_matrix,
            fg_color="#5780c0",
            text_color="white",
            width=120
        )
        transpose_button.grid(row=0, column=0, padx=5, pady=2)

        determinant_button = ctk.CTkButton(
            button_frame2, 
            text="Calculate Determinant", 
            command=self.calculate_determinant,
            fg_color="#5780c0",
            text_color="white",
            width=120
        )
        determinant_button.grid(row=0, column=1, padx=5, pady=2)

        clear_button = ctk.CTkButton(
            button_frame2, 
            text="Clear", 
            command=self.clear_all,
            fg_color="#5780c0",
            text_color="white",
            width=120
        )
        clear_button.grid(row=0, column=2, padx=5, pady=2)

        # Result label
        self.result_label = ctk.CTkLabel(
            main_frame, 
            text="Result:", 
            font=("Helvetica", 14, "bold")
        )
        self.result_label.pack(pady=2)

        # Result text box with reduced height
        self.result_text = ctk.CTkTextbox(
            main_frame, 
            height=150,  # Reduced height
            width=400,
            font=("Helvetica", 12)
        )
        self.result_text.pack(pady=5)

        # Home button
        home_button = ctk.CTkButton(
            main_frame,
            text="Home",
            command=self.go_home,
            fg_color="#050C9C",
            text_color="white",
            width=120
        )
        home_button.pack(pady=5)

    def parse_matrix(self, matrix_str):
        try:
            return Matrix([[float(num) for num in row.split()] for row in matrix_str.split(",")])
        except ValueError:
            messagebox.showerror("Error", "Invalid matrix format.")
            return None

    def display_result(self, result):
        self.result_text.configure(state="normal")
        self.result_text.delete("1.0", ctk.END)
        self.result_text.insert("1.0", str(result))
        self.result_text.configure(state="disabled")

    def clear_all(self):
        self.entry1.delete(0, ctk.END)
        self.entry2.delete(0, ctk.END)
        self.scalar_entry.delete(0, ctk.END)
        self.result_text.configure(state="normal")
        self.result_text.delete("1.0", ctk.END)
        self.result_text.configure(state="disabled")

    def go_home(self):
        self.window.destroy()
        Pages().run()

    def add_matrices(self):
        matrix1 = self.parse_matrix(self.entry1.get())
        matrix2 = self.parse_matrix(self.entry2.get())
        if matrix1 and matrix2:
            try:
                result = matrix1.add(matrix2)
                self.display_result(result)
            except ValueError as e:
                messagebox.showerror("Error", str(e))

    def multiply_matrices(self):
        matrix1 = self.parse_matrix(self.entry1.get())
        matrix2 = self.parse_matrix(self.entry2.get())
        if matrix1 and matrix2:
            try:
                result = matrix1.multiply(matrix2)
                self.display_result(result)
            except ValueError as e:
                messagebox.showerror("Error", str(e))

    def scalar_multiply(self):
        try:
            scalar = float(self.scalar_entry.get())
            matrix = self.parse_matrix(self.entry1.get())
            if matrix:
                result = matrix.scalar_multiply(scalar)
                self.display_result(result)
        except ValueError:
            messagebox.showerror("Error", "Invalid scalar value or matrix format.")

    def transpose_matrix(self):
        matrix = self.parse_matrix(self.entry1.get())
        if matrix:
            try:
                result = matrix.transpose()
                self.display_result(result)
            except ValueError as e:
                messagebox.showerror("Error", str(e))

    def calculate_determinant(self):
        matrix = self.parse_matrix(self.entry1.get())
        if matrix:
            try:
                result = matrix.determinant()
                self.display_result(f"Determinant: {result}")
            except ValueError as e:
                messagebox.showerror("Error", str(e))

def main():
    Pages().run()

main()  