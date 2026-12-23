
import pickle


def save_data(data, filename):
    try:
        with open(filename, "wb") as file:

            pickle.dump(data, file)

        print("Data saved successfully.")

    except OSError as e:
        print("Error saving data:", e)


def load_data(filename):
    try:
        with open(filename, "rb") as file:
            return pickle.load(file)

    except FileNotFoundError:
        print("File does not exist.")
        return None

    except (pickle.PickleError, EOFError):
        print("Invalid or corrupted Pickle file.")
        return None


# Application data
students = [
    {"name": "Ravi", "marks": 90},
    {"name": "Priya", "marks": 95}
]

save_data(students, "students.pkl")

loaded_data = load_data("students.pkl")

print("Loaded data:")
print(loaded_data)