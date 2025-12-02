from abc import ABC, abstractmethod
from tkinter import ttk
from tkinter import ttk, messagebox 
import tkinter as tk
import math


class Pages:
    def __init__(self, window):
        self.window = window
        self.window.title("Multi-functional Calculator")
        self.window.geometry("590x560+400+100")
        self.window.configure(bg='#F0E6EF')

        # Create and configure a style
        style = ttk.Style()
        style.theme_use('clam')  # Modern theme
        style.configure('TButton', font=('Helvetica', 12), padding=(20, 15), background='#9C89B8', foreground='white')
        style.configure('Help.TButton', font=('Helvetica', 14), padding=(20, 15), background='#B8BEDD', foreground='white')
        style.configure('TFrame', background='#f0f0f0')
        style.configure('TLabel', font=('Helvetica', 14), background='#f0f0f0', foreground='black')

        frame = ttk.Frame(self.window, style='TFrame')
        frame.pack(expand=True, fill='both')

        frame.columnconfigure(0, weight=1)
        frame.columnconfigure(1, weight=1)
        frame.columnconfigure(2, weight=1)

        frame.rowconfigure(0, weight=1)
        frame.rowconfigure(1, weight=1)
        frame.rowconfigure(2, weight=1)
        frame.rowconfigure(3, weight=1)
        frame.rowconfigure(4, weight=1)

        # Create Buttons for Calculator Modes
        btn1 = ttk.Button(frame, text="Basic Calculator", style='TButton', command=self.open_basic_calculator)
        btn1.grid(row=0, column=1, padx=50, pady=20, sticky="senw")

        btn2 = ttk.Button(frame, text="Factoring Calculator", style='TButton', command=self.open_factoring_calculator)
        btn2.grid(row=1, column=1, padx=50, pady=20, sticky="senw")

        btn3 = ttk.Button(frame, text="Scientific Calculator", style='TButton', command=self.open_scientific_calculator)
        btn3.grid(row=2, column=1, padx=50, pady=20, sticky="senw")

        btn4 = ttk.Button(frame, text="Graphing Calculator", style='TButton', command=self.open_help)
        btn4.grid(row=3, column=1, padx=50, pady=20, sticky="senw")
        
        btn5 = ttk.Button(frame, text="Matrix Calculator", style='TButton', command=self.open_matrix_calculator)
        btn5.grid(row=4, column=1, padx=50, pady=20, sticky="senw")

    def open_basic_calculator(self):
        self.window.withdraw()
        BasicCalculator(self.window)

    def open_factoring_calculator(self):
        self.window.withdraw()
        FactoringCalculator(self.window)

    def open_scientific_calculator(self):
        self.window.withdraw()
        ScientificCalculator(self.window)

    def open_help(self):
        # Placeholder for help screen
        self.window.withdraw()
        Help(self.window)
    
    def open_matrix_calculator(self):
        self.window.withdraw()
        MatrixCalculator(self.window)
        
    def show(self):
        self.window.deiconify()

class ConstantWindowScale(ABC):
    def __init__(self):
        self.root = tk.Toplevel()
        self.root.title(self.__class__.__name__)
        self.root.geometry("600x650+400+100")
        self.root.configure(bg='#F0E6EF')
    @abstractmethod
    def create_widgets(self):
        pass
# Abstract base class for calculators
class Calculator(ABC):
    def __init__(self, root):
        self.root = tk.Toplevel(root)
        self.root.title(self.__class__.__name__)
        self.root.geometry("590x560+400+100")
        self.root.configure(bg='#F0E6EF')
        
    def go_home(self, root):
        """Return to the main page."""
        self.root.destroy()
        root.deiconify()

# Basic Calculator Page
class BasicCalculator(Calculator):
    def __init__(self, root):
        super().__init__(root)
        self.create_widgets()

    def create_widgets(self):
        # The existing code for creating widgets in BasicCalculator
        style = ttk.Style()
        style.configure('TButton', padding=(30,25), font=("Helvetica", 18), background='#9C89B8', foreground='white')
        style.configure('TLabel', font=("Helvetica", 16))
        style.configure('Equal.TButton', padding=(30, 25), font=("Helvetica", 18), background='#EFC3E6', foreground='white')
        style.configure('Home.TButton', padding=(30, 25), font=("Helvetica", 18), background='#B8BEDD', foreground='white')

        self.entry = ttk.Entry(self.root, font=("Helvetica", 30), width=30)
        self.entry.pack(fill=tk.BOTH, expand=False, padx=10, pady=10)

        self.create_buttons()
        

    def create_buttons(self):
        button_frame = ttk.Frame(self.root)
        button_frame.pack(expand=True,fill="both")

        buttons = [
            "7", "8", "9", "/",
            "4", "5", "6", "*",
            "1", "2", "3", "-",
            "C", "0", "=", "+"
        ]

        row, col = 1, 0
        for button_text in buttons:
            
            if button_text == "=":
                button = ttk.Button(button_frame, text=button_text, style='Equal.TButton')
            else:
                button = ttk.Button(button_frame, text=button_text)
            button.grid(row=row, column=col, padx=10, pady=10, sticky="nsew")
            
            button_frame.grid_columnconfigure(col, weight=1)
            button_frame.grid_rowconfigure(row, weight=1)
            
            col += 1
            if col > 3:
                col = 0
                row += 1
            button.bind("<Button-1>", self.on_button_click)

    def on_button_click(self, event):
        text = event.widget.cget("text")
        if text == "=":
            try:
                result = eval(self.entry.get())
                self.entry.delete(0, tk.END)
                self.entry.insert(tk.END, str(result))
            except Exception as e:
                self.entry.delete(0, tk.END)
                self.entry.insert(tk.END, "Error")
        elif text == "C":
            self.entry.delete(0, tk.END)
        else:
            self.entry.insert(tk.END, text)

    
        # Add Home Button
        home_button = ttk.Button(self.root, text="Home", command=lambda: self.go_home(), style='Home.TButton')
        home_button.pack()

    def go_home(self):
        """Return to the main page."""
        self.root.destroy()  # Destroy the current Toplevel window
        self.root.master.deiconify()  # Show the main window again

class FactoringCalculator(Calculator):
    def __init__(self, root):
        super().__init__(root)
        self.create_widgets()

    def create_widgets(self):
        # The existing code for creating widgets in FactoringCalculator
        style = ttk.Style()
        style.configure('TLabel', font=("Helvetica", 16), background='#F0E6EF', foreground="black")
        style.configure('TButton', padding=10, font=("Helvetica", 16), background='#9C89B8', foreground='white')
        style.configure('Home.TButton', padding=10, font=("Helvetica", 16), background='#B8BEDD', foreground='white')

        label = ttk.Label(self.root, text="Factoring Calculator", style='TLabel')
        label.pack(pady=20)

        self.label_a = ttk.Label(self.root, text="Enter coefficient a:", style='TLabel')
        self.label_a.pack(fill=tk.BOTH, expand=False, padx=10, pady=10)
        self.entry_a = ttk.Entry(self.root, font=("Helvetica", 16))
        self.entry_a.pack(fill=tk.BOTH, expand=False, padx=10, pady=10)

        self.label_b = ttk.Label(self.root, text="Enter coefficient b:", style='TLabel')
        self.label_b.pack(fill=tk.BOTH, expand=False, padx=10, pady=10)
        self.entry_b = ttk.Entry(self.root, font=("Helvetica", 16))
        self.entry_b.pack(fill=tk.BOTH, expand=False, padx=10, pady=10)

        self.label_c = ttk.Label(self.root, text="Enter coefficient c:", style='TLabel')
        self.label_c.pack(fill=tk.BOTH, expand=False, padx=10, pady=10)
        self.entry_c = ttk.Entry(self.root, font=("Helvetica", 16))
        self.entry_c.pack(fill=tk.BOTH, expand=False, padx=10, pady=10)

        solve_button = ttk.Button(self.root, text="Solve", command=self.solve)
        solve_button.pack(fill=tk.BOTH, expand=False, padx=10, pady=10)

        self.result_label = ttk.Label(self.root, text="", style='TLabel', foreground="red")
        self.result_label.pack(fill=tk.BOTH, expand=False, padx=10, pady=10)

 # Add Home Button
        home_button = ttk.Button(self.root, text="Home", command=lambda: self.go_home(), style='Home.TButton')
        home_button.pack(fill=tk.BOTH, expand=False, padx=10, pady=10)

    def go_home(self):
        """Return to the main page."""
        self.root.destroy()  # Destroy the current Toplevel window
        self.root.master.deiconify()  # Show the main window again

    def solve(self):
        try:
            a = float(self.entry_a.get())
            b = float(self.entry_b.get())
            c = float(self.entry_c.get())
            d = b**2 - 4*a*c
            if d < 0:
                self.result_label.config(text="No Real Roots")
            elif d == 0:
                root = -b / (2*a)
                self.result_label.config(text=f"Root: {root:.2f}")
            else:
                root1 = (-b + math.sqrt(d)) / (2*a)
                root2 = (-b - math.sqrt(d)) / (2*a)
                self.result_label.config(text=f"Roots: {root1:.2f}, {root2:.2f}")
        except ValueError:
            self.result_label.config(text="Invalid Input")

class ScientificCalculator:
    def __init__(self, root):
        self.root = tk.Toplevel(root)
        self.root.title("Scientific Calculator")
        self.root.geometry("790x560+400+100")

        style = ttk.Style()
        style.configure('TButton', padding=(30, 25), font=("Helvetica", 10), background='#9C89B8', foreground='white')
        style.configure('Equal.TButton', padding=(30, 25), font=("Helvetica", 12), background='#EFC3E6', foreground='white')
        style.configure('Home.TButton', padding=(30, 25), font=("Helvetica", 12), background='#B8BEDD', foreground='white')

        # Defining these arrays
        self.standardCalcCharacters = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9', '+', '-', '*', '/', '.', '(', ')']
        self.operatorCharacters = ['+', '-', '*', '/', '=', 'x!', '%', 'Exp']

        self.operator = []
        self.operatorDisplay = []
        self.oldBtnValue = ''
        self.oldBtnValueForDisplay = ''
        self.answer = ''
       
        self.root.rowconfigure(0,weight=1)
        self.root.rowconfigure(1,weight=1)
        self.root.rowconfigure(2,weight=1)
        self.root.rowconfigure(3,weight=1)
        self.root.rowconfigure(4,weight=1)
        self.root.rowconfigure(5,weight=1)
        self.root.rowconfigure(6,weight=1)
        self.root.columnconfigure(0,weight=1)
        self.root.columnconfigure(1,weight=1)
        self.root.columnconfigure(2,weight=1)
        self.root.columnconfigure(3,weight=1)
        self.root.columnconfigure(4,weight=1)
        self.root.columnconfigure(5,weight=1)
        self.root.columnconfigure(6,weight=1)        
        
        self.textInput = tk.StringVar()
        self.txtDisplay = ttk.Entry(self.root, textvariable=self.textInput, font=("Helvetica", 30), width=30, style='Entry.TEntry', justify='right')
        self.txtDisplay.grid(row=0, column=0, columnspan=7, pady=1, sticky="nsew")
        self.txtDisplay.insert(0, "0")

        self.allcharacters =["C", "CE", "√", "+", "π", "cos", "tan",
                      "7", "8", "9", "-", "sin", "e", "mod",
                      "4", "5", "6", "*", "x!", "log10", "log",
                      "1", "2", "3", "/", "%", "(", ")",
                      "0", ".", "acos", "asin",  "=", "Exp"]


        self.init_calc_window()

        home_button = ttk.Button(self.root, text="Home", command=lambda: self.go_home(root), style='Home.TButton')
        home_button.grid(row=len(self.allcharacters) // 7 + 1, column=6, pady=1, padx=5, sticky="nsew")

    def init_calc_window(self):
        for i, char in enumerate(self.allcharacters):
            if char == "=":
            # Apply special style for "=" button
                btn = ttk.Button(self.root, text=char, style='Equal.TButton', command=lambda x=char: self.btn_click_func(x))
            else:
                btn = ttk.Button(self.root, text=char, command=lambda x=char: self.btn_click_func(x))
            btn.grid(row=(i // 7) + 1, column=i % 7, pady=5, padx=5, sticky='nsew')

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
                self._handle_math_operation('math.cos(math.radians(', 'cos(')
            elif btnValue == 'sin':
                self._handle_math_operation('math.sin(math.radians(', 'sin(')
            elif btnValue == 'tan':
                self._handle_math_operation('math.tan(math.radians(', 'tan(')
            elif btnValue == 'asin':
                self._handle_math_operation('math.degrees(math.asin(', 'asin(')
            elif btnValue == 'acos':
                self._handle_math_operation('math.degrees(math.acos(', 'acos(')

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

            # Handling special buttons like factorial, percentage, etc.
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

            # Evaluate result when "=" is pressed
            elif btnValue == '=':
                self._calculate_result()

            elif btnValue == 'C':
                self._handle_clear()

            elif btnValue == 'CE':
                self.operator = []
                self.operatorDisplay = []

            self.textInput.set(''.join(self.operatorDisplay))  # Update display

        except Exception as e:
            self.operatorDisplay = ["Error"]
            self.operator = []
            self.textInput.set('Error')


    def _handle_math_operation(self, math_func, display_func):
        """Handles mathematical operations that require an argument in parentheses."""
        operatorStr = ''.join(self.operator)
        if operatorStr.isdigit() or self.oldBtnValue.isdigit() or self.oldBtnValueForDisplay in ['π', 'e']:
            self.oldBtnValue = f'*{math_func}'
            self.oldBtnValueForDisplay = f'*{display_func}'
        else:
            self.oldBtnValue = math_func
            self.oldBtnValueForDisplay = display_func
        self.operator.append(self.oldBtnValue)
        self.operatorDisplay.append(self.oldBtnValueForDisplay)
    def _handle_constant_operation(self, constant_func, constant_symbol):
        operatorStr = ''.join(self.operator)
        if operatorStr.isdigit():
            self.oldBtnValue = f'*{constant_func}'
            self.oldBtnValueForDisplay = f'*{constant_symbol}'
        else:
            self.oldBtnValue = constant_func
            self.oldBtnValueForDisplay = constant_symbol
        self.operator.append(self.oldBtnValue)
        self.operatorDisplay.append(self.oldBtnValueForDisplay)

    def _handle_percentage(self):
        operatorStr = ''.join(self.operator)
        if "(" in operatorStr:
            num_parentheses = operatorStr.count('(')
            self.operator.append(num_parentheses * ")")
        self.oldBtnValue = operatorStr + "*0.01"
        self.oldBtnValueForDisplay = ''.join(self.operatorDisplay) + "%"
        self.operator = [self.oldBtnValue]
        self.operatorDisplay = [self.oldBtnValueForDisplay]

    def _handle_factorial(self):
        """Handles the factorial operation."""
        operatorStr = ''.join(self.operator)
        if operatorStr.isdigit() or str(eval(operatorStr)).isdigit():
            self.oldBtnValue = f"math.factorial({operatorStr})"
            self.oldBtnValueForDisplay = f"{operatorStr}!"
        self.operator = [self.oldBtnValue]
        self.operatorDisplay = [self.oldBtnValueForDisplay]


    def _calculate_result(self):
        """Calculates the result, closing any open parentheses."""
        operatorStr = ''.join(self.operator)
        if operatorStr.count('(') > operatorStr.count(')'):
            num_open_parentheses = operatorStr.count('(') - operatorStr.count(')')
            self.operator.extend([')'] * num_open_parentheses)  # Close any unclosed parentheses
            operatorStr = ''.join(self.operator)
        self.answer = str(eval(operatorStr))
        self.operatorDisplay = [self.answer]
        self.operator = []
        self.oldBtnValue = "="


    def _handle_clear(self):
        if self.operator:
            del self.operator[-1]
            del self.operatorDisplay[-1]
        if self.operator:
            self.oldBtnValue = self.operator[-1]
            self.oldBtnValueForDisplay = self.operatorDisplay[-1]
        else:
            self.oldBtnValue = ''
            self.oldBtnValueForDisplay = ''

    def go_home(self, root):
        """Return to the main page."""
        self.root.destroy()
        root.deiconify()
         
class GraphingCalculator:
    def __init__(self, parent):
        self.parent = parent
        self.create_widgets()
        # Bind the canvas resize event to dynamically redraw axes and replot the graph
        self.canvas.bind("<Configure>", self.on_resize)

    def create_widgets(self):
        # Instruction label for sinusoidal wave examples
        self.instruction_label = ttk.Label(
            self.parent, text="Enter an equation (e.g., sin(x), cos(2*x + 3), x**2 + 5*x - 3)", font=("Helvetica", 12)
        )
        self.instruction_label.grid(row=0, column=0, padx=20, pady=5, sticky="ew")

        # Entry widget for the function
        self.equation_entry = ttk.Entry(self.parent, font=("Helvetica", 16), width=40)
        self.equation_entry.grid(row=1, column=0, padx=20, pady=10, sticky="ew")

        # Frame for buttons
        button_frame = ttk.Frame(self.parent)
        button_frame.grid(row=2, column=0, pady=10)

        # Plot button
        self.plot_button = ttk.Button(button_frame, text="Plot", command=self.plot_graph)
        self.plot_button.grid(row=0, column=0, padx=5)

        # Clear button
        self.clear_button = ttk.Button(button_frame, text="Clear", command=self.clear_graph)
        self.clear_button.grid(row=0, column=1, padx=5)

        # Canvas for plotting
        self.canvas = tk.Canvas(self.parent, bg='white', width=500, height=500)
        self.canvas.grid(row=3, column=0, padx=20, pady=10, sticky="nsew")

        # Label to display any errors
        self.result_label = ttk.Label(self.parent, text="",foreground="red")  # Change background color
        self.result_label.grid(row=5, column=0,columnspan=2, pady=5)  # Use sticky="ew" for horizontal stretching

        # Make the grid responsive
        self.parent.grid_rowconfigure(3, weight=1)
        self.parent.grid_columnconfigure(0, weight=1)

    def on_resize(self, event):
        # Redraw the axes and replot the graph when the canvas is resized
        self.draw_axes()
        self.plot_graph()

    def draw_axes(self):
        self.canvas.delete("axes")  # Remove previous axes
        canvas_width = self.canvas.winfo_width()
        canvas_height = self.canvas.winfo_height()
        center_x = canvas_width // 2
        center_y = canvas_height // 2
        scale = canvas_width / 20  # Dynamic scale based on width

        # Draw Y-axis
        self.canvas.create_line(center_x, 0, center_x, canvas_height, fill='black', tags="axes")
        # Draw X-axis
        self.canvas.create_line(0, center_y, canvas_width, center_y, fill='black', tags="axes")

        # Draw x-axis ticks and labels
        for i in range(-10, 11):
            x_pos = center_x + i * scale
            self.canvas.create_line(x_pos, center_y - 5, x_pos, center_y + 5, fill='black', tags="axes")
            self.canvas.create_text(x_pos, center_y + 15, text=str(i), font=("Helvetica", 10), tags="axes")

        # Draw y-axis ticks and labels
        for i in range(-10, 11):
            y_pos = center_y - i * scale
            self.canvas.create_line(center_x - 5, y_pos, center_x + 5, y_pos, fill='black', tags="axes")
            self.canvas.create_text(center_x - 15, y_pos, text=str(i), font=("Helvetica", 10), tags="axes")

    def plot_graph(self):
        self.canvas.delete("graph")  # Clear previous graph points
        equation = self.equation_entry.get()
        canvas_width = self.canvas.winfo_width()
        canvas_height = self.canvas.winfo_height()
        center_x = canvas_width // 2
        center_y = canvas_height // 2
        scale = canvas_width / 20  # Adjust scaling factor dynamically

        # Define allowed functions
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
            for pixel_x in range(-center_x, center_x):
                x = pixel_x / scale  # Convert pixel x to graph x
                try:
                    y = eval(equation, {"__builtins__": None}, {**allowed_functions, "x": x})
                    y_pixel = center_y - y * scale  # Convert graph y to pixel y
                    if -center_y <= y_pixel <= canvas_height:
                        self.canvas.create_line(
                            center_x + pixel_x, y_pixel, center_x + pixel_x + 1, y_pixel, fill='blue', tags="graph"
                        )
                except Exception as plot_error:
                    self.result_label.config(text=f"Invalid Input")
                    # self.result_label.config(text="")
                    break

            self.draw_axes()  # Redraw axes after plotting

        except Exception as e:
            self.result_label.config(text=f"Error: {e}")  # Display errors in the label
            print("Work?")

    def clear_graph(self):
        """Clear the entry field and the canvas."""
        self.equation_entry.delete(0, tk.END)  # Clear the entry box
        self.canvas.delete("graph")            # Remove any drawn graph
        self.result_label.config(text="")      # Clear any error messages
        self.draw_axes()                       # Redraw the axes


class Help:
    def __init__(self, root):
        self.root = tk.Toplevel(root)
        self.root.title("Graphing Calculator")
        self.root.geometry("600x600+400+100")
        self.root.configure(bg='#B8BEDD')  # Set background color for the window

        # Make the window resizable and configure layout
        self.root.rowconfigure(0, weight=1)
        self.root.columnconfigure(0, weight=1)
        style = ttk.Style()
        style.configure('TLabel', font=("Helvetica", 16), background='#B8BEDD', foreground="black")
        style.configure('TButton', font=("Helvetica", 14))

        # Create the graphing calculator frame in the help window
        self.calculator_frame = tk.Frame(self.root, bg='#B8BEDD')
        self.calculator_frame.grid(row=0, column=0, sticky="nsew", padx=20, pady=20)

        self.graphing_calculator = GraphingCalculator(self.calculator_frame)

        # Add Home Button at the bottom
        home_button = ttk.Button(self.root, text="Homsse", command=lambda: self.go_home(root))
        home_button.grid(row=1, column=0, padx=20, pady=10, sticky="ew")

    def go_home(self, root):
        """Return to the main page."""
        self.root.destroy()  # Close the help window
        root.deiconify()     # Show the main window again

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

class MatrixCalculator: 
    def __init__(self, root):
        self.root = tk.Toplevel(root)
        self.root.title(self.__class__.__name__)
        self.root.configure(bg='#F0E6EF')
        self.create_widgets()
        self.root.geometry("600x650+400+100")

    def create_widgets(self):
        ttk.Label(self.root, text="Matrix 1 (rows separated by commas):").pack(pady=5)
        self.entry1 = ttk.Entry(self.root, width=50)
        self.entry1.pack(pady=5)

        ttk.Label(self.root, text="Matrix 2 (rows separated by commas):").pack(pady=5)
        self.entry2 = ttk.Entry(self.root, width=50)
        self.entry2.pack(pady=5)
        
        ttk.Label(self.root, text="Enter Scalar value:").pack(pady=5)
        self.scalar_entry = ttk.Entry(self.root, width=50)
        self.scalar_entry.pack(pady=5)
        # Creating a frame to hold the matrix operation buttons
        button_frame = ttk.Frame(self.root, width=250, height=250)
        button_frame.pack(pady=10)

        # Add Matrices button at row 0, column 0
        add_button = ttk.Button(button_frame, text="Add Matrices", command=self.add_matrices)
        add_button.grid(row=0, column=0, padx=5, pady=5)

        # Multiply Matrices button at row 0, column 1
        multiply_button = ttk.Button(button_frame, text="Multiply Matrices", command=self.multiply_matrices)
        multiply_button.grid(row=0, column=1, padx=5, pady=5)

        # Scalar Multiply button at row 0, column 2
        scalar_multiply_button = ttk.Button(button_frame, text="Scalar Multiply", command=self.scalar_multiply)
        scalar_multiply_button.grid(row=0, column=2, padx=5, pady=5)

        # Transpose Matrix button at row 1, column 0
        transpose_button = ttk.Button(button_frame, text="Transpose Matrix", command=self.transpose_matrix)
        transpose_button.grid(row=1, column=0, padx=5, pady=5)

        # Calculate Determinant button at row 1, column 1
        determinant_button = ttk.Button(button_frame, text="Calculate Determinant", command=self.calculate_determinant)
        determinant_button.grid(row=1, column=1, padx=5, pady=5)

        # Clear button at row 1, column 2
        clear_button = ttk.Button(button_frame, text="Clear", command=self.clear_all)
        clear_button.grid(row=1, column=2, padx=5, pady=5)

        # Home button at row 2, column 1
        # home_button = ttk.Button(button_frame, text="Home", command=self.go_home)
        # home_button.grid(row=2, column=1, padx=5, pady=5)


        self.result_label = ttk.Label(self.root, text="Result:", font=("Helvetica", 12))
        self.result_label.pack(pady=5)

        self.result_text = tk.Text(self.root, height=10, state='disabled')
        self.result_text.pack(pady=10)

        ttk.Button(self.root, text="Home", command=self.go_home).pack(pady=10)

    def parse_matrix(self, matrix_str):
        try:
            return Matrix([[float(num) for num in row.split()] for row in matrix_str.split(",")])
        except ValueError:
            messagebox.showerror("Error", "Invalid matrix format.")
            return None

    def add_matrices(self):
        m1 = self.parse_matrix(self.entry1.get())
        m2 = self.parse_matrix(self.entry2.get())
        if m1 and m2:
            try:
                result = m1.add(m2)
                self.display_result(result)
            except ValueError as e:
                messagebox.showerror("Error", str(e))

    def multiply_matrices(self):
        m1 = self.parse_matrix(self.entry1.get())
        m2 = self.parse_matrix(self.entry2.get())
        if m1 and m2:
            try:
                result = m1.multiply(m2)
                self.display_result(result)
            except ValueError as e:
                messagebox.showerror("Error", str(e))

    def scalar_multiply(self):
        m1 = self.parse_matrix(self.entry1.get())
        try:
            scalar = float(self.scalar_entry.get())
            if m1:
                result = m1.scalar_multiply(scalar)
                self.display_result(result)
        except ValueError:
            messagebox.showerror("Input Error", "Please enter a valid scalar.")

    def transpose_matrix(self):
        m1 = self.parse_matrix(self.entry1.get())
        if m1:
            result = m1.transpose()
            self.display_result(result)

    def calculate_determinant(self):
        m1 = self.parse_matrix(self.entry1.get())
        if m1:
            try:
                det = m1.determinant()
                self.display_result(f"Determinant: {det}")
            except ValueError as e:
                messagebox.showerror("Error", str(e))

    def clear_all(self):
        self.entry1.delete(0, tk.END)
        self.entry2.delete(0, tk.END)
        self.scalar_entry.delete(0, tk.END)
        self.result_text.config(state="normal")
        self.result_text.delete(1.0, tk.END)
        self.result_text.config(state="disabled")


    def append_to_entry(self, char):
        focused_widget = self.focus_get()
        if isinstance(focused_widget, tk.Entry):
            current_text = focused_widget.get()
            focused_widget.delete(0, tk.END)
            if char == "Space":
                focused_widget.insert(tk.END, current_text + " ")
            else:
                focused_widget.insert(tk.END, current_text + char)

    def delete_last_character(self):
        focused_widget = self.focus_get()
        if isinstance(focused_widget, tk.Entry):
            current_text = focused_widget.get()
            if current_text:
                focused_widget.delete(len(current_text) - 1, tk.END)

    def display_result(self, result):
        self.result_text.config(state="normal")
        self.result_text.delete(1.0, tk.END)
        self.result_text.insert(tk.END, str(result))
        self.result_text.config(state="disabled")
        
    def go_home(self):
        """Return to the main page."""
        self.root.destroy()  # Destroy the current calculator window
        self.root.master.deiconify() 
        # root.deiconify()

# Main class: Initialize the application
class Main:
    def __init__(self):
        self.window = tk.Tk()
        Pages(self.window)
        self.window.mainloop()

if __name__ == "__main__":
    Main()