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
2. Run the Application

**Using Google Colab:**
1. Open the project notebook in Google Colab.
2. Run the notebook cells in order.
3. Once all cells have executed, the Gradio interface will appear.
4. Use the interface to create a profile, add meals, view daily summaries, and save or load records.

**Using a Local Python Environment:**
1. Make sure Python 3.10 or higher is installed.
2. Install the required package using `pip install gradio`.
3. Run the Python application file from your project folder.

---

## Project Files and Repository Structure

The repository includes the following project materials:

- **Phase 1:** Problem statement and project requirements.
- **Phase 2:** Python implementation and testing.
- **Phase 3:** Gradio interface and application screenshots.
- **Phase 4:** Final project report and supporting documentation.
- **Sample Data:** `meal_logs.json` containing example saved meal records.
- **Source Code:** Python application or Jupyter Notebook.

---

## Data Storage

The application uses a JSON file named `meal_logs.json` to store daily meal records.

Each saved record contains:
- User name
- Daily calorie goal
- Meal details
- Total calories
- Total protein
- Daily goal status

Records are organised by date using the `YYYY-MM-DD` format.

The JSON file can be opened in a text editor to view previously saved records.

---

## Testing

The application was tested using different scenarios, including:

- Normal meal entries with valid calorie and protein values.
- Boundary testing when the total intake matches the daily goal.
- Invalid input testing to check error handling.
- Corrected input testing after an invalid entry.
- Saving and loading daily records.

Test evidence and screenshots are included in the project repository.

---

## Conclusion

This project demonstrates the practical application of Python programming concepts through an interactive meal-tracking application. It combines object-oriented programming, data structures, conditional statements, exception handling, file handling, JSON storage, and a Gradio-based user interface.
