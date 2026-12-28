# Workout Tracker Pro (Branch Version)

A command-line workout tracking application written in Python. It allows users to log bodyweight and weighted exercises, manage their workout history, and export reports to CSV.

## Features
- **Object-Oriented Design:** Uses inheritance (`Exercise` and `WeightedExercise`) and composition (`WorkoutLog`).
- **Type Safety:** Fully annotated with Python `Type Hints`.
- **Persistent Storage:** Automatically saves and loads workout data in `JSON` format.
- **CSV Export:** Generates clean tabular reports (`workouts.csv`) ready for Excel or Google Sheets.
- **Interactive CLI Menu:** Add, view, delete exercises, and export reports with input validation.

## Setup & Run

1. **Clone the repository:**
   ```bash
   git clone https://github.com
   cd workout-tracer
   ```

2. **Create and activate a virtual environment:**
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. **Run the application:**
   ```bash
   python main.py
   ```
