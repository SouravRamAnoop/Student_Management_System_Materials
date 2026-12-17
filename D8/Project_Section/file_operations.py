
import json

# Load student records from JSON file
def load_students():

    try:
        with open("students.json", "r") as file:

            return json.load(file)

    except FileNotFoundError:

        return []

    except json.JSONDecodeError:

        print("JSON file is empty or invalid.")

        return []

# Save student records into JSON file
def save_students(students):

    with open("students.json", "w") as file:

        json.dump(students, file, indent=4)