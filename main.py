import csv
import json
class Exercise:
    def __init__(self, name: str, sets: int, reps: int) -> None:
        self.name = name
        self.sets = sets
        self.reps = reps
    def to_dict(self) -> dict:
        return {"type": "base", "name": self.name, "sets": self.sets, "reps": self.reps}
    def __str__(self) ->str:
        return f"{self.name}: {self.sets}*{self.reps}"
class WeightedExercise(Exercise):
    def __init__(self, name: str, sets: int, reps: int, weight: float) -> None:
        super().__init__(name, sets, reps)
        self.weight = weight
    def to_dict(self) -> dict:
        data = super().to_dict()
        data["type"] = "weighted"
        data["weight"] = self.weight
        return data
    def __str__(self) ->str:
        return f"{self.name}: {self.sets}*{self.reps} ({self.weight} kg)"
class WorkoutLog:
    def __init__(self, filename: str = "workouts.json") -> None:
        self.filename = filename
        self.exercises: list[Exercise] = self.load_workouts()
    def load_workouts(self) -> list[Exercise]:
        try:
            with open(self.filename, "r", encoding="utf-8")as file:
                data = json.load(file)
            exercises = []
            for item in data:
                if item["type"] == "weighted":
                    exercises.append(
                        WeightedExercise(
                            item["name"],
                            item["sets"],
                            item["reps"],
                            item["weight"]
                        )
                    )
                else:
                    exercises.append(
                        Exercise(item["name"], item["sets"], item["reps"])
                    )
            return exercises
        except (FileNotFoundError, json.JSONDecodeError):
            return []
    def save_workouts(self) -> None:
        data_to_save = []
        for exercise in self.exercises:
            data_to_save.append(exercise.to_dict())
        with open(self.filename, "w", encoding="utf-8")as file:
            json.dump(data_to_save, file, ensure_ascii=False, indent=4)
    def add_exercise(self, exercise:Exercise) -> None:
        self.exercises.append(exercise)
        self.save_workouts()
    def export_to_csv(self, filename: str = "workouts.csv"):
        with open(filename, "w", newline="", encoding="utf-8")as file:
            writer=csv.writer(file)
            writer.writerow(["Type", "Name", "Sets", "Reps", "Weight"])
            for ex in self.exercises:
                weight = getattr(ex, "weight", 0)
                writer.writerow([ex.to_dict()["type"], ex.name, ex.sets, ex.reps, weight])
    def delete_exercise(self, name: str, )-> bool:
        for ex in self.exercises:
            if ex.name.strip().lower() == name.strip().lower():
                self.exercises.remove(ex)
                self.save_workouts()
                return True
            return False
    def get_stats(self) -> tuple[int, float]:
        total_sets = 0
        total_volume = 0.0
        for ex in self.exercises:
            total_sets = total_sets + ex.sets
            weight = getattr(ex, "weight", 0)
            total_volume += ex.sets * ex.reps * weight
        return total_sets, total_volume
log = WorkoutLog()
while True:
    print(
          "\n1 - Show all exercises",
          "\n2 - Add exercises",
          "\n3 - Delete exercise",
          "\n4 - Export to CVS",
          "\n5 - Workout stats",
          "\n0 - Exit")
    choice = input("Choose an action: ").strip()
    if choice == "1":
        if not log.exercises:
            print("The list is empty")
        else:
            for ex in log.exercises:
                print(ex)
    if choice == "2":
        try:
            name = input("Enter exercise name: ").strip()
            sets = int(input("Enter number of sets: "))
            reps = int(input("Enter number of reps: "))
            has_weight = input("Additional weight? (yes/no)").strip().lower()
            if has_weight in "yes, y":
                weight = float(input("Enter weight (kg): "))
                log.add_exercise(WeightedExercise(name, sets, reps, weight))
            else:
                log.add_exercise(Exercise(name, sets, reps))
            print("Exercise added!")
        except ValueError:
            print("Error: sets, reps, and weight must be numbers!")
    if choice == "3":
        name = input("Enter exercise name: ").strip()
        if log.delete_exercise(name):
            print("Delete!")
        else:
            print("Not found")
    if choice == "4":
        log.export_to_csv()
        print("Exported in workouts.csv")
    if choice == "5":
        sets, volume = log.get_stats()
        print(f"Total sets: {sets} | Total volume: {volume} kg")
    if choice == "0":
        break