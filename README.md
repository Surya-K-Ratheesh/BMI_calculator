# 🏋️‍♂️ Advanced BMI Calculator & Tracker

An elegant, feature-rich desktop application built with Python and Tkinter. This tool goes beyond simple BMI calculation by offering multi-user profile management, database-backed history tracking, goal setting, and interactive data visualization.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Tkinter](https://img.shields.io/badge/GUI-Tkinter-lightgrey.svg)
![SQLite](https://img.shields.io/badge/Database-SQLite3-green.svg)
![Matplotlib](https://img.shields.io/badge/Visualization-Matplotlib-orange.svg)

---

## ✨ Features

* **👥 Multi-User Profiles:** Create and manage unique profiles for different users, storing individual base heights and target metrics.
* **🌓 Adaptive UI (Light/Dark Mode):** Seamlessly toggle between light and dark themes for a comfortable viewing experience.
* **📊 Interactive Data Visualization:** Uses Matplotlib to generate embedded, dual-subplot graphs tracking your BMI and Weight trends over time.
* **🎯 Goal Tracking:** Set specific target weights and BMIs. The application calculates your exact distance to your goals and displays target lines directly on your trend graphs.
* **💾 Persistent Local Storage:** All profiles and historical measurements are safely stored in a local SQLite database (`bmi_history.db`).
* **📅 Custom Date Logging:** Forgot to log yesterday? The built-in date picker allows you to log historical data accurately.

---

## 📸 Screenshots

*(Replace these placeholder links with actual screenshots of your app running!)*

> **Light Mode & Data Entry**
> ![Light Mode Placeholder](https://via.placeholder.com/800x400?text=Insert+Light+Mode+Screenshot+Here)

> **Dark Mode & Trend Analysis Visualization**
> ![Dark Mode Placeholder](https://via.placeholder.com/800x400?text=Insert+Dark+Mode+Data+Graph+Screenshot+Here)

---

## 🛠️ Tech Stack

* **Frontend GUI:** Python `tkinter` & `ttk`
* **Data Visualization:** `matplotlib` (using `FigureCanvasTkAgg` for Tkinter integration)
* **Backend / Database:** `sqlite3` (Python Standard Library)
* **Date Management:** `datetime` (Python Standard Library)

---

## 🚀 Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/Surya-K-Ratheesh/bmi-calculator-tracker.git](https://github.com/Surya-K-Ratheesh/bmi-calculator-tracker.git)
   cd bmi-calculator-tracker