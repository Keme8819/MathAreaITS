"""
GUI Interface for Math Area ITS
Creates the user interface using tkinter
"""

import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import math

class AreaCalculatorGUI:
    def __init__(self, ontology_manager):
        """
        Initialize the GUI
        
        Args:
            ontology_manager: Instance of OntologyManager
        """
        self.onto_manager = ontology_manager
        self.root = tk.Tk()
        self.root.title("Let's Learn Maths - Intelligent Tutoring System by Kelvin")
        self.root.geometry("900x700")
        self.root.configure(bg='#f0f0f0')
        
        # Variables
        self.selected_shape = tk.StringVar()
        self.parameter_entries = {}
        
        self.create_widgets()
    
    def create_widgets(self):
        """Create all GUI widgets"""
        
        # Title
        title_frame = tk.Frame(self.root, bg='#2c3e50', pady=15)
        title_frame.pack(fill='x')
        
        title_label = tk.Label(
            title_frame,
            text="📐 Math Area Calculator - Intelligent Tutoring System",
            font=('Arial', 18, 'bold'),
            bg='#2c3e50',
            fg='white'
        )
        title_label.pack()
        
        subtitle_label = tk.Label(
            title_frame,
            text="Learn to calculate areas of different shapes",
            font=('Arial', 10),
            bg='#2c3e50',
            fg='#ecf0f1'
        )
        subtitle_label.pack()
        
        # Main content frame
        main_frame = tk.Frame(self.root, bg='#f0f0f0')
        main_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Left panel - Shape selection and input
        left_panel = tk.Frame(main_frame, bg='white', relief='raised', bd=2)
        left_panel.grid(row=0, column=0, sticky='nsew', padx=(0, 10))
        
        # Right panel - Results and explanation
        right_panel = tk.Frame(main_frame, bg='white', relief='raised', bd=2)
        right_panel.grid(row=0, column=1, sticky='nsew')
        
        main_frame.columnconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        main_frame.rowconfigure(0, weight=1)
        
        # === LEFT PANEL CONTENT ===
        
        # Shape Selection
        selection_frame = tk.LabelFrame(left_panel, text="Step 1: Select Shape", font=('Arial', 12, 'bold'), bg='white', padx=15, pady=10)
        selection_frame.pack(fill='x', padx=15, pady=15)
        
        tk.Label(selection_frame, text="Choose a shape:", font=('Arial', 10), bg='white').pack(anchor='w')
        
        shapes = self.onto_manager.get_all_shapes()
        self.shape_combo = ttk.Combobox(
            selection_frame,
            textvariable=self.selected_shape,
            values=shapes,
            state='readonly',
            font=('Arial', 11),
            width=25
        )
        self.shape_combo.pack(pady=5, fill='x')
        self.shape_combo.bind('<<ComboboxSelected>>', self.on_shape_selected)
        
        # Parameters Input Frame
        self.input_frame = tk.LabelFrame(left_panel, text="Step 2: Enter Measurements", font=('Arial', 12, 'bold'), bg='white', padx=15, pady=10)
        self.input_frame.pack(fill='both', expand=True, padx=15, pady=(0, 15))
        
        self.input_container = tk.Frame(self.input_frame, bg='white')
        self.input_container.pack(fill='both', expand=True)
        
        # Formula Display
        formula_frame = tk.LabelFrame(left_panel, text="Formula", font=('Arial', 11, 'bold'), bg='white', padx=15, pady=10)
        formula_frame.pack(fill='x', padx=15, pady=(0, 15))
        
        self.formula_label = tk.Label(
            formula_frame,
            text="Select a shape to see its formula",
            font=('Arial', 11),
            bg='#e8f4f8',
            fg='#2980b9',
            pady=10,
            relief='solid',
            bd=1
        )
        self.formula_label.pack(fill='x')
        
        # Buttons
        button_frame = tk.Frame(left_panel, bg='white', pady=10)
        button_frame.pack(fill='x', padx=15)
        
        self.calculate_btn = tk.Button(
            button_frame,
            text="Calculate Area",
            command=self.calculate_area,
            font=('Arial', 12, 'bold'),
            bg='#27ae60',
            fg='white',
            padx=20,
            pady=10,
            cursor='hand2',
            relief='raised',
            bd=3
        )
        self.calculate_btn.pack(side='left', expand=True, fill='x', padx=(0, 5))
        
        clear_btn = tk.Button(
            button_frame,
            text="Clear",
            command=self.clear_inputs,
            font=('Arial', 11),
            bg='#e74c3c',
            fg='white',
            padx=20,
            pady=10,
            cursor='hand2'
        )
        clear_btn.pack(side='right', expand=True, fill='x', padx=(5, 0))
        
        # === RIGHT PANEL CONTENT ===
        
        # Result Display
        result_frame = tk.LabelFrame(right_panel, text="Result", font=('Arial', 12, 'bold'), bg='white', padx=15, pady=10)
        result_frame.pack(fill='x', padx=15, pady=15)
        
        self.result_label = tk.Label(
            result_frame,
            text="Area will be displayed here",
            font=('Arial', 16, 'bold'),
            bg='#fff9e6',
            fg='#2c3e50',
            pady=15,
            relief='solid',
            bd=2
        )
        self.result_label.pack(fill='x')
        
        # Explanation Display
        explanation_frame = tk.LabelFrame(right_panel, text="How to Calculate", font=('Arial', 12, 'bold'), bg='white', padx=15, pady=10)
        explanation_frame.pack(fill='both', expand=True, padx=15, pady=(0, 15))
        
        self.explanation_text = scrolledtext.ScrolledText(
            explanation_frame,
            wrap=tk.WORD,
            font=('Arial', 10),
            height=8,
            bg='#fafafa',
            relief='flat'
        )
        self.explanation_text.pack(fill='both', expand=True)
        self.explanation_text.insert('1.0', "Select a shape to see explanation...")
        self.explanation_text.config(state='disabled')
        
        # Step-by-Step Guide
        steps_frame = tk.LabelFrame(right_panel, text="Step-by-Step Guide", font=('Arial', 12, 'bold'), bg='white', padx=15, pady=10)
        steps_frame.pack(fill='both', expand=True, padx=15, pady=(0, 15))
        
        self.steps_text = scrolledtext.ScrolledText(
            steps_frame,
            wrap=tk.WORD,
            font=('Arial', 10),
            height=6,
            bg='#fafafa',
            relief='flat'
        )
        self.steps_text.pack(fill='both', expand=True)
        self.steps_text.insert('1.0', "Select a shape to see step-by-step guide...")
        self.steps_text.config(state='disabled')
        
        # Example Problems Button
        example_btn = tk.Button(
            right_panel,
            text="Show Example Problems",
            command=self.show_example_problems,
            font=('Arial', 11),
            bg='#3498db',
            fg='white',
            padx=15,
            pady=8,
            cursor='hand2'
        )
        example_btn.pack(padx=15, pady=(0, 15))
    
    def on_shape_selected(self, event=None):
        """Handle shape selection"""
        shape = self.selected_shape.get()
        
        # Clear previous inputs
        for widget in self.input_container.winfo_children():
            widget.destroy()
        self.parameter_entries.clear()
        
        # Get required parameters
        parameters = self.onto_manager.get_required_parameters(shape)
        
        # Create input fields
        for i, param in enumerate(parameters):
            param_frame = tk.Frame(self.input_container, bg='white')
            param_frame.pack(fill='x', pady=5)
            
            label = tk.Label(
                param_frame,
                text=f"{param.capitalize()}:",
                font=('Arial', 10),
                bg='white',
                width=10,
                anchor='w'
            )
            label.pack(side='left')
            
            entry = tk.Entry(
                param_frame,
                font=('Arial', 11),
                width=15,
                relief='solid',
                bd=1
            )
            entry.pack(side='left', padx=(5, 0))
            
            unit_label = tk.Label(
                param_frame,
                text="cm",
                font=('Arial', 10),
                bg='white'
            )
            unit_label.pack(side='left', padx=(5, 0))
            
            self.parameter_entries[param] = entry
        
        # Update formula
        formula = self.onto_manager.get_shape_formula(shape)
        self.formula_label.config(text=formula)
        
        # Update explanation
        explanation = self.onto_manager.get_shape_explanation(shape)
        self.explanation_text.config(state='normal')
        self.explanation_text.delete('1.0', 'end')
        self.explanation_text.insert('1.0', explanation)
        self.explanation_text.config(state='disabled')
        
        # Update step-by-step guide
        steps = self.onto_manager.get_step_by_step_guide(shape)
        self.steps_text.config(state='normal')
        self.steps_text.delete('1.0', 'end')
        self.steps_text.insert('1.0', steps)
        self.steps_text.config(state='disabled')
        
        # Clear result
        self.result_label.config(text="Area will be displayed here")
    
    def calculate_area(self):
        """Calculate and display area"""
        shape = self.selected_shape.get()
        
        if not shape:
            messagebox.showwarning("No Shape Selected", "Please select a shape first!")
            return
        
        # Collect parameters
        parameters = {}
        try:
            for param_name, entry in self.parameter_entries.items():
                value = entry.get().strip()
                if not value:
                    messagebox.showwarning("Missing Input", f"Please enter {param_name}!")
                    return
                
                param_value = float(value)
                if param_value <= 0:
                    messagebox.showerror("Invalid Input", f"{param_name} must be positive!")
                    return
                
                parameters[param_name] = param_value
        except ValueError:
            messagebox.showerror("Invalid Input", "Please enter valid numbers!")
            return
        
        # Calculate area
        area = self.onto_manager.calculate_area(shape, parameters)
        
        # Display result
        self.result_label.config(
            text=f"Area = {area:.2f} cm²",
            bg='#d4edda',
            fg='#155724'
        )
        
        # Show calculation process
        calculation = self.generate_calculation_text(shape, parameters, area)
        
        messagebox.showinfo(
            "Calculation Complete",
            calculation,
            parent=self.root
        )
    
    def generate_calculation_text(self, shape, parameters, area):
        """Generate detailed calculation text"""
        if shape in ["Triangle", "RightTriangle", "EquilateralTriangle", "IsoscelesTriangle"]:
            return f"Calculation:\nArea = 0.5 × {parameters['base']} × {parameters['height']}\nArea = 0.5 × {parameters['base'] * parameters['height']}\nArea = {area:.2f} cm²"
        
        elif shape == "Rectangle":
            return f"Calculation:\nArea = {parameters['length']} × {parameters['width']}\nArea = {area:.2f} cm²"
        
        elif shape == "Square":
            return f"Calculation:\nArea = {parameters['side']} × {parameters['side']}\nArea = {parameters['side']}²\nArea = {area:.2f} cm²"
        
        elif shape == "Circle":
            return f"Calculation:\nArea = π × {parameters['radius']}²\nArea = 3.14159 × {parameters['radius'] * parameters['radius']}\nArea = {area:.2f} cm²"
        
        elif shape == "Trapezoid":
            return f"Calculation:\nArea = 0.5 × ({parameters['base1']} + {parameters['base2']}) × {parameters['height']}\nArea = 0.5 × {parameters['base1'] + parameters['base2']} × {parameters['height']}\nArea = {area:.2f} cm²"
        
        return f"Area = {area:.2f} cm²"
    
    def show_example_problems(self):
        """Show example problems for selected shape"""
        shape = self.selected_shape.get()
        
        if not shape:
            messagebox.showwarning("No Shape Selected", "Please select a shape first!")
            return
        
        examples = self.onto_manager.get_example_problems(shape)
        
        # Create example window
        example_window = tk.Toplevel(self.root)
        example_window.title(f"Example Problems - {shape}")
        example_window.geometry("600x400")
        example_window.configure(bg='white')
        
        # Title
        title = tk.Label(
            example_window,
            text=f"Example Problems: {shape}",
            font=('Arial', 14, 'bold'),
            bg='#3498db',
            fg='white',
            pady=10
        )
        title.pack(fill='x')
        
        # Examples text
        examples_text = scrolledtext.ScrolledText(
            example_window,
            wrap=tk.WORD,
            font=('Arial', 11),
            padx=15,
            pady=15
        )
        examples_text.pack(fill='both', expand=True, padx=10, pady=10)
        
        for i, example in enumerate(examples, 1):
            examples_text.insert('end', f"Example {i}:\n{example}\n\n")
        
        examples_text.config(state='disabled')
        
        # Close button
        close_btn = tk.Button(
            example_window,
            text="Close",
            command=example_window.destroy,
            font=('Arial', 11),
            bg='#e74c3c',
            fg='white',
            padx=20,
            pady=8
        )
        close_btn.pack(pady=10)
    
    def clear_inputs(self):
        """Clear all inputs and results"""
        self.selected_shape.set('')
        self.shape_combo.set('')
        
        for widget in self.input_container.winfo_children():
            widget.destroy()
        self.parameter_entries.clear()
        
        self.formula_label.config(text="Select a shape to see its formula")
        self.result_label.config(text="Area will be displayed here", bg='#fff9e6', fg='#2c3e50')
        
        self.explanation_text.config(state='normal')
        self.explanation_text.delete('1.0', 'end')
        self.explanation_text.insert('1.0', "Select a shape to see explanation...")
        self.explanation_text.config(state='disabled')
        
        self.steps_text.config(state='normal')
        self.steps_text.delete('1.0', 'end')
        self.steps_text.insert('1.0', "Select a shape to see step-by-step guide...")
        self.steps_text.config(state='disabled')
    
    def run(self):
        """Start the GUI"""
        self.root.mainloop()