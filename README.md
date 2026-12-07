# Daily Meal and Calorie Intake Tracker

**Course:** DBTE7556 – Introduction to Python Programming  
**Program:** Bachelor of Computer Applications (BCA) Year 1  
**Instructor:** Dr. C. Komathi Jeyakaran  
**Assessment:** CA4 Python Application Project and Viva Voce  

## Team Members & PRNs
- **Aarathi Menon** – 26030321002[cite: 8]
- **Mysha Azeem** – 26030321026[cite: 8]
- **Rumaisa Fathima** – 26030321030[cite: 8]

---

## Project Overview
The **Daily Meal and Calorie Intake Tracker** is a Python application built with an interactive Gradio web interface and persistent JSON storage (`meal_logs.json`)[cite: 7, 8]. It enables university students and fitness trackers to configure a daily calorie target, log meals across Breakfast, Lunch, Snack, and Dinner, calculate total calorie and protein intake, evaluate goal status (`Under Goal`, `On Target`, or `Surplus`), and save or retrieve daily logs by date (`YYYY-MM-DD`)[cite: 8].

---

## Key Python Concepts & Features
- **Object-Oriented Programming (`DailyMealTracker` class):** Encapsulates user profile state, meal records, calculations, and persistence logic[cite: 8].
- **Data Structures:** 
  - **Tuple:** `(user_name, daily_goal)` stores immutable profile details[cite: 8].
  - **List of Dictionaries:** Stores individual meal entries with keys for `meal_type`, `food`, `calories`, and `protein`[cite: 8].
- **Control Structures & Loops:** Iterates through logged meals to aggregate totals and uses `if / elif / else` conditional branching for status evaluation[cite: 8].
- **Exception Handling:** Validates numeric inputs and positive boundaries using `try / except` blocks and Gradio error alerts[cite: 7, 8].
- **File Handling:** Uses Python's built-in `json` module to persist and reload daily logs indexed by date[cite: 8].

---

## Required Packages
- `gradio` (v4.0 or higher)
- Python 3.10+ (Standard library modules used: `json`)

---

## How to Launch the Application
1. Install Gradio in your terminal:
   ```bash
   pip install gradio
