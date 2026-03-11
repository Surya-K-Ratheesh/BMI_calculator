import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3
from datetime import datetime
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

class BMICalculatorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Advanced BMI Calculator & Tracker")
        self.root.geometry("600x500")
        
        self.setup_database()
        self.create_widgets()

    def setup_database(self):
        """Initializes SQLite database for user data storage."""
        self.conn = sqlite3.connect("bmi_history.db")
        self.cursor = self.conn.cursor()
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS bmi_records (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT NOT NULL,
                weight REAL NOT NULL,
                height REAL NOT NULL,
                bmi REAL NOT NULL,
                category TEXT NOT NULL,
                timestamp TEXT NOT NULL
            )
        ''')
        self.conn.commit()

    def create_widgets(self):
        """Builds the user interface."""
        # Input Frame
        input_frame = ttk.LabelFrame(self.root, text="New Measurement")
        input_frame.pack(padx=10, pady=10, fill="x")

        ttk.Label(input_frame, text="User Name:").grid(row=0, column=0, padx=5, pady=5, sticky="W")
        self.name_entry = ttk.Entry(input_frame)
        self.name_entry.grid(row=0, column=1, padx=5, pady=5)

        ttk.Label(input_frame, text="Weight (kg):").grid(row=1, column=0, padx=5, pady=5, sticky="W")
        self.weight_entry = ttk.Entry(input_frame)
        self.weight_entry.grid(row=1, column=1, padx=5, pady=5)

        ttk.Label(input_frame, text="Height (cm):").grid(row=2, column=0, padx=5, pady=5, sticky="W")
        self.height_entry = ttk.Entry(input_frame)
        self.height_entry.grid(row=2, column=1, padx=5, pady=5)

        calc_btn = ttk.Button(input_frame, text="Calculate & Save", command=self.process_bmi)
        calc_btn.grid(row=3, column=0, columnspan=2, pady=10)

        # Result Label
        self.result_label = ttk.Label(input_frame, text="BMI: -- | Category: --", font=("Helvetica", 12, "bold"))
        self.result_label.grid(row=4, column=0, columnspan=2, pady=5)

        # History & Visualization Frame
        hist_frame = ttk.LabelFrame(self.root, text="Trend Analysis")
        hist_frame.pack(padx=10, pady=5, fill="both", expand=True)

        ttk.Label(hist_frame, text="Enter Name to View History:").pack(pady=5)
        self.search_entry = ttk.Entry(hist_frame)
        self.search_entry.pack(pady=5)
        
        view_btn = ttk.Button(hist_frame, text="Show BMI Trend", command=self.plot_history)
        view_btn.pack(pady=5)

        # Plot Area
        self.plot_frame = ttk.Frame(hist_frame)
        self.plot_frame.pack(fill="both", expand=True)

    def get_bmi_category(self, bmi):
        """Classifies BMI into standard health categories."""
        if bmi < 18.5: return "Underweight"
        elif 18.5 <= bmi < 24.9: return "Normal weight"
        elif 25.0 <= bmi < 29.9: return "Overweight"
        else: return "Obesity"

    def process_bmi(self):
        """Validates input, calculates BMI, updates GUI, and saves to DB."""
        name = self.name_entry.get().strip()
        
        if not name:
            messagebox.showerror("Input Error", "Please enter a username.")
            return

        try:
            weight = float(self.weight_entry.get())
            height_cm = float(self.height_entry.get())

            if weight <= 0 or height_cm <= 0:
                raise ValueError("Values must be positive.")
            if height_cm > 300 or weight > 500:
                raise ValueError("Values are out of realistic bounds.")

        except ValueError as e:
            messagebox.showerror("Input Error", f"Invalid numerical input: {e}")
            return

        # Calculation
        height_m = height_cm / 100
        bmi = round(weight / (height_m ** 2), 2)
        category = self.get_bmi_category(bmi)

        # Update GUI
        self.result_label.config(text=f"BMI: {bmi} | Category: {category}")

        # Database Insertion
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.cursor.execute('''
            INSERT INTO bmi_records (username, weight, height, bmi, category, timestamp)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (name, weight, height_cm, bmi, category, timestamp))
        self.conn.commit()
        
        messagebox.showinfo("Success", "Record saved successfully!")

    def plot_history(self):
        """Fetches historical data for a user and embeds a Matplotlib graph."""
        name = self.search_entry.get().strip()
        if not name:
            messagebox.showwarning("Input Error", "Please enter a username to search.")
            return

        self.cursor.execute('SELECT timestamp, bmi FROM bmi_records WHERE username = ? ORDER BY timestamp ASC', (name,))
        records = self.cursor.fetchall()

        if not records:
            messagebox.showinfo("No Data", f"No records found for user: {name}")
            return

        dates = [row[0][:10] for row in records] # Extract just the YYYY-MM-DD
        bmis = [row[1] for row in records]

        # Clear previous plots
        for widget in self.plot_frame.winfo_children():
            widget.destroy()

        # Create Matplotlib Figure
        fig, ax = plt.subplots(figsize=(5, 3), dpi=100)
        ax.plot(dates, bmis, marker='o', linestyle='-', color='b')
        ax.set_title(f"BMI Trend for {name}")
        ax.set_xlabel("Date")
        ax.set_ylabel("BMI")
        ax.grid(True, linestyle='--', alpha=0.6)
        
        # Format X-axis to prevent label overlap
        plt.xticks(rotation=45, ha='right')
        fig.tight_layout()

        # Embed in Tkinter
        canvas = FigureCanvasTkAgg(fig, master=self.plot_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill="both", expand=True)

if __name__ == "__main__":
    root = tk.Tk()
    app = BMICalculatorApp(root)
    root.mainloop()