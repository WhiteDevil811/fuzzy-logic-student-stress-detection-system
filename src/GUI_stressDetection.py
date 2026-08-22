import tkinter as tk
from tkinter import ttk, messagebox
import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl
import time

class FuzzyStressSystem:
    def __init__(self):
        # Define universe range
        self.x_range = np.arange(0, 5.1, 0.1)
        
        # Create fuzzy variables
        self.study = ctrl.Antecedent(self.x_range, 'Study')
        self.sleep = ctrl.Antecedent(self.x_range, 'Sleep')
        self.exercise = ctrl.Antecedent(self.x_range, 'Exercise')
        self.social = ctrl.Antecedent(self.x_range, 'Social')
        self.workload = ctrl.Antecedent(self.x_range, 'Workload')
        self.overwhelmed = ctrl.Antecedent(self.x_range, 'Overwhelmed')
        self.anxiety = ctrl.Antecedent(self.x_range, 'Anxiety')
        self.timemgmt = ctrl.Antecedent(self.x_range, 'Time Management')
        self.breaks = ctrl.Antecedent(self.x_range, 'Breaks')
        self.stress = ctrl.Consequent(self.x_range, 'Stress')
        
        # Define membership functions
        self.define_mfs()
        
        # Define rules
        self.rules = self.define_rules()
        
        # Create control system
        self.stress_ctrl = ctrl.ControlSystem(self.rules)
        self.stress_sim = ctrl.ControlSystemSimulation(self.stress_ctrl)
    
    def define_mfs(self):
        # Define membership functions using triangular shapes
        self.study.automf(5, names=['Very Low', 'Low', 'Medium', 'High', 'Very High'])
        self.sleep.automf(5, names=['Very Low', 'Low', 'Medium', 'High', 'Very High'])
        self.exercise.automf(5, names=['Very Low', 'Low', 'Medium', 'High', 'Very High'])
        self.social.automf(5, names=['Very Low', 'Low', 'Medium', 'High', 'Very High'])
        self.workload.automf(5, names=['Very Low', 'Low', 'Medium', 'High', 'Very High'])
        self.overwhelmed.automf(5, names=['Very Low', 'Low', 'Medium', 'High', 'Very High'])
        self.anxiety.automf(5, names=['Very Low', 'Low', 'Medium', 'High', 'Very High'])
        self.timemgmt.automf(5, names=['Very Low', 'Low', 'Medium', 'High', 'Very High'])
        self.breaks.automf(5, names=['Very Low', 'Low', 'Medium', 'High', 'Very High'])
        
        self.stress['Very Low'] = fuzz.trimf(self.x_range, [0, 0, 1.5])
        self.stress['Low'] = fuzz.trimf(self.x_range, [0.5, 1.5, 2.5])
        self.stress['Medium'] = fuzz.trimf(self.x_range, [1.5, 2.5, 3.5])
        self.stress['High'] = fuzz.trimf(self.x_range, [2.5, 3.5, 4.5])
        self.stress['Very High'] = fuzz.trimf(self.x_range, [3.5, 4.5, 5])
    
    def define_rules(self):
        # Define all the rules based on your requirements
        return [
            # Highest stress rules
            ctrl.Rule(self.sleep['Very High'] & self.study['Very High'], self.stress['Very High']),
            ctrl.Rule(self.overwhelmed['Very High'] & self.anxiety['Very High'], self.stress['Very High']),
            ctrl.Rule(self.workload['Very High'] & self.breaks['Very Low'], self.stress['Very High']),
            ctrl.Rule(self.timemgmt['Very Low'] & self.anxiety['Very High'], self.stress['Very High']),
            ctrl.Rule(self.exercise['Very Low'] & self.social['Very Low'], self.stress['Very High']),
            
            # High stress rules
            ctrl.Rule(self.sleep['High'] & self.study['High'], self.stress['High']),
            ctrl.Rule(self.exercise['Low'] & self.social['Low'], self.stress['High']),
            ctrl.Rule(self.overwhelmed['High'] & self.workload['High'], self.stress['High']),
            ctrl.Rule(self.anxiety['High'] & self.timemgmt['Low'], self.stress['High']),
            ctrl.Rule(self.breaks['Low'] & self.workload['High'], self.stress['High']),
            
            # Moderate stress rules
            ctrl.Rule(self.sleep['Medium'] & self.study['Medium'], self.stress['Medium']),
            ctrl.Rule(self.exercise['Medium'] & self.social['Medium'], self.stress['Medium']),
            ctrl.Rule(self.workload['Medium'] & self.overwhelmed['Medium'], self.stress['Medium']),
            ctrl.Rule(self.anxiety['Medium'] & self.timemgmt['Medium'], self.stress['Medium']),
            ctrl.Rule(self.breaks['Medium'] & self.workload['Medium'], self.stress['Medium']),
            
            # Low stress rules
            ctrl.Rule(self.sleep['Low'] & self.study['Low'], self.stress['Low']),
            ctrl.Rule(self.exercise['High'] & self.social['High'], self.stress['Low']),
            ctrl.Rule(self.workload['Low'] & self.overwhelmed['Low'], self.stress['Low']),
            ctrl.Rule(self.anxiety['Low'] & self.timemgmt['High'], self.stress['Low']),
            ctrl.Rule(self.breaks['High'] & self.workload['Low'], self.stress['Low']),
            
            # Lowest stress rules
            ctrl.Rule(self.sleep['Very Low'] & self.study['Very Low'], self.stress['Very Low']),
            ctrl.Rule(self.exercise['Very High'] & self.social['Very High'], self.stress['Very Low']),
            ctrl.Rule(self.workload['Very Low'] & self.overwhelmed['Very Low'], self.stress['Very Low']),
            ctrl.Rule(self.anxiety['Very Low'] & self.timemgmt['Very High'], self.stress['Very Low']),
            ctrl.Rule(self.breaks['Very High'] & self.workload['Very Low'], self.stress['Very Low'])
        ]
    
    def predict_stress(self, inputs):
        """Predict stress level based on input values"""
        # Map string inputs to numerical values
        mapping = {
            "Very Low": 0,
            "Low": 1,
            "Medium": 2,
            "High": 3,
            "Very High": 4
        }
        
        # Set inputs to the fuzzy system
        self.stress_sim.input['Study'] = mapping[inputs['study']]
        self.stress_sim.input['Sleep'] = mapping[inputs['sleep']]
        self.stress_sim.input['Exercise'] = mapping[inputs['exercise']]
        self.stress_sim.input['Social'] = mapping[inputs['social']]
        self.stress_sim.input['Workload'] = mapping[inputs['workload']]
        self.stress_sim.input['Overwhelmed'] = mapping[inputs['overwhelmed']]
        self.stress_sim.input['Anxiety'] = mapping[inputs['anxiety']]
        self.stress_sim.input['Time Management'] = mapping[inputs['time_management']]
        self.stress_sim.input['Breaks'] = mapping[inputs['breaks']]
        
        # Compute the result
        self.stress_sim.compute()
        
        # Get the output stress level
        stress_value = self.stress_sim.output['Stress']
        
        # Map to fuzzy terms
        if stress_value <= 1.0:
            return "Very Low", stress_value
        elif stress_value <= 2.0:
            return "Low", stress_value
        elif stress_value <= 3.0:
            return "Medium", stress_value
        elif stress_value <= 4.0:
            return "High", stress_value
        else:
            return "Very High", stress_value


class StressDetectionApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Student Stress Level Detection")
        self.root.geometry("800x700")
        self.root.configure(bg="#f0f8ff")  # Light blue background
        
        # Initialize fuzzy system
        self.fuzzy_system = FuzzyStressSystem()
        
        # Create main frame
        self.main_frame = ttk.Frame(root)
        self.main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Header
        header = ttk.Label(
            self.main_frame, 
            text="Student Stress Level Detection", 
            font=("Arial", 20, "bold"),
            foreground="#2c3e50"
        )
        header.pack(pady=(0, 20))
        
        # Create input fields
        self.input_fields = {}
        self.create_input_fields()
        
        # Create button frame
        button_frame = ttk.Frame(self.main_frame)
        button_frame.pack(pady=20)
        
        # Detect button
        detect_btn = ttk.Button(
            button_frame, 
            text="Detect Stress Level", 
            command=self.detect_stress,
            width=20
        )
        detect_btn.pack(side=tk.LEFT, padx=10)
        
        # Reset button
        reset_btn = ttk.Button(
            button_frame, 
            text="Reset Form", 
            command=self.reset_form,
            width=15
        )
        reset_btn.pack(side=tk.LEFT, padx=10)
        
        # Result frame
        self.result_frame = ttk.LabelFrame(
            self.main_frame, 
            text="Stress Detection Result",
            padding=20
        )
        self.result_frame.pack(fill=tk.BOTH, expand=True, pady=10)
        
        # Initially hide result frame
        self.result_frame.pack_forget()
    
    def create_input_fields(self):
        # Input fields configuration
        fields = [
            ("Study Level", "study_level", [
                ("School", "Very Low"),
                ("Diploma", "Low"),
                ("Bachelor's Degree", "Medium"),
                ("Master's Degree", "High"),
                ("PhD", "Very High")
            ]),
            ("Study Hours", "study", [
                ("< 1 hour", "Very Low"),
                ("1-2 hours", "Low"),
                ("3-4 hours", "Medium"),
                ("5-6 hours", "High"),
                ("> 6 hours", "Very High")
            ]),
            ("Sleep Hours", "sleep", [
                ("< 1 hour", "Very High"),
                ("1-2 hours", "High"),
                ("3-4 hours", "Medium"),
                ("5-6 hours", "Low"),
                ("> 6 hours", "Very Low")
            ]),
            ("Exercise Frequency", "exercise", [
                ("Never", "Very High"),
                ("1-2 times", "High"),
                ("3-4 times", "Medium"),
                ("5-6 times", "Low"),
                ("Daily", "Very Low")
            ]),
            ("Social Interaction", "social", [
                ("None", "Very High"),
                ("< 1 hour", "High"),
                ("1-2 hours", "Medium"),
                ("3-4 hours", "Low"),
                ("> 4 hours", "Very Low")
            ]),
            ("Academic Workload", "workload", [
                ("Very Low (1)", "Very Low"),
                ("Low (2)", "Low"),
                ("Medium (3)", "Medium"),
                ("High (4)", "High"),
                ("Very High (5)", "Very High")
            ]),
            ("Feeling Overwhelmed", "overwhelmed", [
                ("Never", "Very Low"),
                ("Rarely", "Low"),
                ("Sometimes", "Medium"),
                ("Often", "High"),
                ("Always", "Very High")
            ]),
            ("Anxiety Level", "anxiety", [
                ("Never", "Very Low"),
                ("Rarely", "Low"),
                ("Sometimes", "Medium"),
                ("Often", "High"),
                ("Always", "Very High")
            ]),
            ("Time Management", "time_management", [
                ("Very High (1)", "Very High"),
                ("High (2)", "High"),
                ("Medium (3)", "Medium"),
                ("Low (4)", "Low"),
                ("Very Low (5)", "Very Low")
            ]),
            ("Break Frequency", "breaks", [
                ("Very High (1)", "Very High"),
                ("High (2)", "High"),
                ("Medium (3)", "Medium"),
                ("Low (4)", "Low"),
                ("Very Low (5)", "Very Low")
            ])
        ]
        
        # Create a canvas and scrollbar for the input fields
        canvas = tk.Canvas(self.main_frame, bg="#f0f8ff", highlightthickness=0)
        scrollbar = ttk.Scrollbar(self.main_frame, orient="vertical", command=canvas.yview)
        self.scrollable_frame = ttk.Frame(canvas)
        
        self.scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        
        canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        canvas.pack(side="left", fill="both", expand=True, padx=(0, 10))
        scrollbar.pack(side="right", fill="y")
        
        # Create input fields in the scrollable frame
        for i, (label_text, field_name, options) in enumerate(fields):
            frame = ttk.LabelFrame(self.scrollable_frame, text=label_text, padding=10)
            frame.pack(fill=tk.X, padx=5, pady=5)
            
            # Create variable
            var = tk.StringVar()
            self.input_fields[field_name] = var
            
            # Create radio buttons
            for option_text, fuzzy_value in options:
                rb = ttk.Radiobutton(
                    frame,
                    text=option_text,
                    variable=var,
                    value=fuzzy_value
                )
                rb.pack(anchor=tk.W, padx=5, pady=2)
            
            # Set default value to first option
            if options:
                var.set(options[0][1])
    
    def detect_stress(self):
        try:
            # Collect inputs
            inputs = {}
            for field, var in self.input_fields.items():
                value = var.get()
                if not value:
                    raise ValueError(f"Please select a value for {field}")
                inputs[field] = value
            
            # Predict using fuzzy system
            stress_level, stress_value = self.fuzzy_system.predict_stress({
                'study': inputs['study'],
                'sleep': inputs['sleep'],
                'exercise': inputs['exercise'],
                'social': inputs['social'],
                'workload': inputs['workload'],
                'overwhelmed': inputs['overwhelmed'],
                'anxiety': inputs['anxiety'],
                'time_management': inputs['time_management'],
                'breaks': inputs['breaks']
            })
            
            # Show results
            self.show_results(stress_level, stress_value)
            
        except ValueError as e:
            messagebox.showerror("Input Error", str(e))
        except Exception as e:
            messagebox.showerror("System Error", f"An error occurred: {str(e)}")
    
    def show_results(self, stress_level, stress_value):
        # Clear previous results
        for widget in self.result_frame.winfo_children():
            widget.destroy()
        
        # Show result frame
        self.result_frame.pack(fill=tk.BOTH, expand=True, pady=10)
        
        # Stress level display
        level_frame = ttk.Frame(self.result_frame)
        level_frame.pack(fill=tk.X, pady=(0, 20))
        
        ttk.Label(
            level_frame, 
            text="Detected Stress Level:", 
            font=("Arial", 14)
        ).pack(side=tk.LEFT, padx=(0, 10))
        
        # Color-coded stress level
        colors = {
            "Very Low": "#2ecc71",    # Green
            "Low": "#27ae60",          # Darker Green
            "Medium": "#f1c40f",       # Yellow
            "High": "#e67e22",         # Orange
            "Very High": "#e74c3c"     # Red
        }
        
        level_label = ttk.Label(
            level_frame, 
            text=f"{stress_level} (Score: {stress_value:.2f})", 
            font=("Arial", 14, "bold"),
            foreground=colors[stress_level]
        )
        level_label.pack(side=tk.LEFT)
        
        # Recommendations
        ttk.Label(
            self.result_frame, 
            text="Recommendations:", 
            font=("Arial", 12, "bold")
        ).pack(anchor=tk.W, pady=(10, 5))
        
        recommendations = {
            "Very Low": [
                "Maintain your current healthy habits",
                "Continue your balanced lifestyle",
                "Regularly check in with yourself to maintain low stress"
            ],
            "Low": [
                "Keep up your good practices",
                "Monitor stress levels for any changes",
                "Incorporate mindfulness activities"
            ],
            "Medium": [
                "Practice regular relaxation techniques",
                "Ensure adequate sleep and nutrition",
                "Consider time management strategies"
            ],
            "High": [
                "Prioritize self-care activities",
                "Seek support from counseling services",
                "Review and reduce workload where possible"
            ],
            "Very High": [
                "Seek professional help immediately",
                "Consider reducing academic responsibilities",
                "Prioritize your mental health above all else"
            ]
        }
        
        # Create recommendation text
        rec_frame = ttk.Frame(self.result_frame)
        rec_frame.pack(fill=tk.X, pady=(0, 10))
        
        for i, recommendation in enumerate(recommendations[stress_level]):
            ttk.Label(
                rec_frame, 
                text=f"• {recommendation}", 
                font=("Arial", 11)
            ).pack(anchor=tk.W, padx=10, pady=2)
        
        # Additional resources
        ttk.Label(
            self.result_frame, 
            text="Campus Resources:", 
            font=("Arial", 12, "bold")
        ).pack(anchor=tk.W, pady=(15, 5))
        
        resources = [
            "Counseling Center: Open Mon-Fri, 9am-5pm",
            "Student Support Services: Room 101, Main Building",
            "24/7 Crisis Hotline: 1-800-123-4567",
            "Wellness Workshops: Every Wednesday at 3pm"
        ]
        
        for resource in resources:
            ttk.Label(
                self.result_frame, 
                text=f"• {resource}", 
                font=("Arial", 11)
            ).pack(anchor=tk.W, padx=10, pady=2)
    
    def reset_form(self):
        """Reset all inputs to default values"""
        for field, var in self.input_fields.items():
            if var:
                # Reset to first option
                options = [opt for opt in var.get()]
                if options:
                    var.set(options[0])
        
        # Hide result frame
        self.result_frame.pack_forget()


# Run the application
if __name__ == "__main__":
    root = tk.Tk()
    app = StressDetectionApp(root)
    root.mainloop()