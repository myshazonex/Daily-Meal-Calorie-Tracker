import json
import gradio as gr

FILE_NAME = "meal_logs.json"


def validate_calories(cal_text):
    calories = float(cal_text)
    if calories <= 0:
        raise ValueError("Calories must be greater than 0.")
    return calories


def validate_protein(pro_text):
    protein = float(pro_text)
    if protein < 0:
        raise ValueError("Protein cannot be negative.")
    return protein


class DailyMealTracker:
    def __init__(self, user_name="Ram", daily_goal=2000):
        self.profile = (str(user_name).strip(), int(daily_goal))
        self.meals = []

    def add_meal(self, meal_type, food_name, calories_text, protein_text):
        if not str(meal_type).strip() or not str(food_name).strip():
            raise ValueError("Meal type and food name are required.")

        calories = validate_calories(calories_text)
        protein = validate_protein(protein_text)

        meal = {
            "meal_type": str(meal_type).strip(),
            "food": str(food_name).strip(),
            "calories": calories,
            "protein": protein,
        }
        self.meals.append(meal)

    def clear_meals(self):
        self.meals = []

    def calculate_totals(self):
        total_calories = 0.0
        total_protein = 0.0

        for meal in self.meals:
            total_calories += meal["calories"]
            total_protein += meal["protein"]

        return total_calories, total_protein

    def check_goal(self):
        total_calories, _ = self.calculate_totals()
        goal = self.profile[1]

        if total_calories < goal:
            return "Under Goal"
        elif total_calories == goal:
            return "On Target"
        else:
            return "Surplus"

    def save_log(self, log_date):
        clean_date = str(log_date).strip()
        if not clean_date:
            raise ValueError("Please enter a date (YYYY-MM-DD) before saving.")

        total_calories, total_protein = self.calculate_totals()
        status = self.check_goal()

        try:
            with open(FILE_NAME, "r", encoding="utf-8") as f:
                all_logs = json.load(f)
        except FileNotFoundError:
            all_logs = {}

        all_logs[clean_date] = {
            "user_name": self.profile[0],
            "daily_goal": self.profile[1],
            "meals": self.meals,
            "total_calories": total_calories,
            "total_protein": total_protein,
            "status": status,
        }

        with open(FILE_NAME, "w", encoding="utf-8") as f:
            json.dump(all_logs, f, indent=2)

        return f"Saved log for {clean_date} to {FILE_NAME}."

    def load_log(self, log_date):
        clean_date = str(log_date).strip()
        if not clean_date:
            raise ValueError("Please enter a date (YYYY-MM-DD) to load.")

        try:
            with open(FILE_NAME, "r", encoding="utf-8") as f:
                all_logs = json.load(f)
        except FileNotFoundError:
            return f"No log file found at {FILE_NAME}."

        if clean_date not in all_logs:
            return f"No log found for date {clean_date}."

        log_data = all_logs[clean_date]
        self.profile = (
            log_data.get("user_name", self.profile[0]),
            int(log_data.get("daily_goal", self.profile[1])),
        )
        self.meals = log_data.get("meals", [])

        return f"Successfully loaded log for {clean_date}."


def start_tracker(user_name, daily_goal):
    user_name = user_name.strip()
    if not user_name:
        raise gr.Error("Enter a user name.")

    try:
        daily_goal = int(float(daily_goal))
    except ValueError:
        raise gr.Error("Enter a valid daily calorie goal.")

    if daily_goal <= 0:
        raise gr.Error("Daily calorie goal must be greater than 0.")

    tracker = DailyMealTracker(user_name, daily_goal)
    active_profile = f"{user_name} | Daily Goal: {daily_goal} kcal"

    return tracker, active_profile, [], "Tracker started."


def add_meal(tracker, meal_type, food_name, calories_text, protein_text):
    if tracker is None:
        raise gr.Error("Start the tracker before adding a meal.")

    try:
        tracker.add_meal(meal_type, food_name, calories_text, protein_text)

        meal_rows = [
            [
                meal["meal_type"],
                meal["food"],
                f"{meal['calories']:.1f}",
                f"{meal['protein']:.1f}",
            ]
            for meal in tracker.meals
        ]

        return tracker, meal_rows, "", "", "", "Meal added successfully."

    except (ValueError, TypeError) as e:
        raise gr.Error(f"Error: {e}")


def show_summary(tracker):
    if tracker is None:
        raise gr.Error("Start the tracker first.")

    total_calories, total_protein = tracker.calculate_totals()
    status = tracker.check_goal()
    goal = tracker.profile[1]

    summary = (
        f"User: {tracker.profile[0]}\n"
        f"Daily Goal: {goal} kcal\n"
        f"Total Calories: {total_calories:.1f} kcal\n"
        f"Total Protein: {total_protein:.1f} g\n"
        f"Goal Status: {status}"
    )

    return summary


def clear_meals(tracker):
    if tracker is None:
        raise gr.Error("Start the tracker first.")

    tracker.clear_meals()
    return tracker, [], "Meals cleared."


def save_tracker_log(tracker, log_date):
    if tracker is None:
        raise gr.Error("Start the tracker first.")

    try:
        message = tracker.save_log(log_date)
        return message
    except (ValueError, OSError) as e:
        raise gr.Error(f"Error: {e}")


def load_tracker_log(tracker, log_date):
    if tracker is None:
        raise gr.Error("Start the tracker first.")

    message = tracker.load_log(log_date)

    if tracker.meals:
        meal_rows = [
            [
                meal["meal_type"],
                meal["food"],
                f"{meal['calories']:.1f}",
                f"{meal['protein']:.1f}",
            ]
            for meal in tracker.meals
        ]
    else:
        meal_rows = []

    return tracker, meal_rows, message, show_summary(tracker)


with gr.Blocks(title="Daily Meal and Calorie Intake Tracker") as demo:
    tracker_state = gr.State()

    gr.Markdown("# Daily Meal and Calorie Intake Tracker")
    gr.Markdown("Enter meals, calculate daily intake, and save or load your meal log.")

    with gr.Row():
        with gr.Column():
            gr.Markdown("### User Profile")
            user_name = gr.Textbox(label="User Name", placeholder="Ram")
            daily_goal = gr.Textbox(label="Daily Calorie Goal (kcal)", placeholder="2000")
            start_button = gr.Button("Start Tracker", variant="primary")

            gr.Markdown("### Add Meal")
            meal_type = gr.Dropdown(
                choices=["Breakfast", "Lunch", "Snack", "Dinner"],
                value="Lunch",
                label="Meal Type",
            )
            food_name = gr.Textbox(label="Food Name", placeholder="Chicken Biryani")
            calories_text = gr.Textbox(label="Calories (kcal)", placeholder="650")
            protein_text = gr.Textbox(label="Protein (g)", placeholder="35")
            add_button = gr.Button("Add Meal")

            gr.Markdown("### Save and Load")
            log_date = gr.Textbox(label="Date (YYYY-MM-DD)", placeholder="2026-12-04")
            save_button = gr.Button("Save Log")
            load_button = gr.Button("Load Log")
            clear_button = gr.Button("Clear Meals")

        with gr.Column():
            gr.Markdown("### Meal Log")
            active_profile = gr.Textbox(
                label="Active Profile",
                interactive=False,
            )
            meal_table = gr.Dataframe(
                headers=["Meal Type", "Food", "Calories (kcal)", "Protein (g)"],
                datatype=["str", "str", "str", "str"],
                value=[],
                interactive=False,
                label="Meals",
            )
            summary_button = gr.Button("Calculate Daily Summary", variant="primary")
            summary = gr.Textbox(
                label="Daily Summary",
                lines=6,
                interactive=False,
            )
            status_message = gr.Textbox(
                label="Status",
                interactive=False,
                value="Ready. Start the tracker to begin.",
            )

    start_button.click(
        start_tracker,
        inputs=[user_name, daily_goal],
        outputs=[tracker_state, active_profile, meal_table, status_message],
        concurrency_id="tracker",
    )

    add_button.click(
        add_meal,
        inputs=[tracker_state, meal_type, food_name, calories_text, protein_text],
        outputs=[tracker_state, meal_table, food_name, calories_text, protein_text, status_message],
        concurrency_id="tracker",
    )

    summary_button.click(
        show_summary,
        inputs=[tracker_state],
        outputs=[summary],
        concurrency_id="tracker",
    )

    clear_button.click(
        clear_meals,
        inputs=[tracker_state],
        outputs=[tracker_state, meal_table, status_message],
        concurrency_id="tracker",
    )

    save_button.click(
        save_tracker_log,
        inputs=[tracker_state, log_date],
        outputs=[status_message],
        concurrency_id="tracker",
    )

    load_button.click(
        load_tracker_log,
        inputs=[tracker_state, log_date],
        outputs=[tracker_state, meal_table, status_message, summary],
        concurrency_id="tracker",
    )

if __name__ == "__main__":
    demo.launch(theme=gr.themes.Soft(primary_hue="green", neutral_hue="slate"))
```[cite: 6]
