import json

file_path = r"C:\Users\User\Desktop\transport_data.json"
summary_path = r"C:\Users\User\Desktop\summary.txt"
second_file_path = r"C:\Users\User\Desktop\routes_info.txt"  # second file for Task 9
missing_file_path = r"C:\Users\User\Desktop\missing.txt"      # nonexistent file for Task 9
json_path = r"C:\Users\User\Desktop\records.json"
username_file = r"C:\Users\User\Desktop\username.json"


# ==========================================
# Task 1: Read the entire file
# ==========================================
print("=== Transport Delay Records ===")
# Using `with` automatically closes the file when exiting the block,
# even if an error occurs inside. This prevents resource leaks and data loss.
with open(file_path, "r", encoding="utf-8") as file:
    contents = file.read().rstrip()
    print(contents)


# ==========================================
# Task 2: Read line by line
# ==========================================
print("\n=== Records (Line by Line) ===")
# Reading line by line is useful for large files because it does not load
# the entire file into memory at once, processing one line at a time instead.
with open(file_path, "r", encoding="utf-8") as file:
    for i, line in enumerate(file, start=1):
        cleaned = line.strip()
        if cleaned:
            print(f"{i}. {cleaned}")


# ==========================================
# Task 3: Keep data after closing the file
# ==========================================
with open(file_path, "r", encoding="utf-8") as file:
    lines = file.readlines()

print("\nRaw lines:", lines)

records = []

for line in lines:
    cleaned_line = line.strip()

    if not cleaned_line:
        continue

    nameN, categoryN, statusN, valueN, codeN = cleaned_line.split(";")

    record = {
        "name": nameN,
        "category": categoryN,
        "status": statusN,
        "value": float(valueN),
        "code": codeN,
    }
    records.append(record)

print("Parsed records:", records)


# ==========================================
# Task 4: Search the file contents
# ==========================================
search_term = input("\nEnter a search term: ").strip()

while not search_term:
    print("Search term cannot be empty. Please enter a valid keyword")
    search_term = input("Enter a search term: ").strip()
else:
    search_lower = search_term.lower()
    matches = []

    for record in records:
        if search_lower in record["name"].lower() or search_lower in record["category"].lower():
            matches.append(record)

    if matches:
        print(f"\nFound {len(matches)} matching record(s):")
        for match in matches:
            print(
                f"{match['name']};{match['category']};{match['status']};"
                f"{match['value']};{match['code']}"
            )
    else:
        print("No matching records")


# ==========================================
# Task 5: Write a summary file
# ==========================================
valuess = []
for record in records:
    valuess.append(record["value"])

with open(summary_path, "w", encoding="utf-8") as file:
    file.write(
        "Topic: Transport\n"
        "Unit: delay (minutes)\n"
        f"Number of records: {len(records)}\n"
        f"Total of numeric values: {sum(valuess)}\n"
        f"The smallest numeric value: {min(valuess)}\n"
        f"The largest numeric value: {max(valuess)}\n"
    )
print(f"\nSummary report saved to {summary_path}")


# ==========================================
# Task 6 and 7: Append a new record & Handle invalid numeric input
# ==========================================
# If you used mode "w" instead of "a", the entire file would be overwritten
# and all previous records would be erased, leaving only the new line.
canceled = False

with open(file_path, "r", encoding="utf-8") as file:
    lines1 = file.readlines()

while True:
    new_line = input(
        "\nInput your new line (name;category;status;value;code) or 'q' to cancel:\n"
    ).strip()

    if new_line.lower() == "q":
        canceled = True
        break

    parts = new_line.split(";")
    if len(parts) != 5:
        print("Invalid format. Please enter exactly 5 fields separated by ';'.")
        continue

    try:
        new_value = float(parts[3])
        if new_value < 0:
            print("Value cannot be negative. You must type 0 or a positive number.")
            continue
    except ValueError:
        print('Invalid datatype for "value" column. You must type only a number.')
        continue

    break

if not canceled:
    with open(file_path, "a", encoding="utf-8") as file:
        if lines1 and not lines1[-1].endswith("\n"):
            file.write("\n")
        file.write(new_line + "\n")
    print("New record appended successfully.")
else:
    print("Operation cancelled. No record was appended.")

with open(file_path, "r", encoding="utf-8") as file:
    lines_test = file.readlines()
    print("Updated file contents:", lines_test)


# ==========================================
# Task 8: Handle division by zero
# ==========================================
def calculate_average(total, count):
    """Calculate the average from a total value and record count."""
    try:
        result = total / count
    except ZeroDivisionError:
        print("Cannot calculate an average with zero records")
        return None
    else:
        return result


print("\nAverage (positive count):", calculate_average(sum(valuess), len(records)))
print("Average (zero count):", calculate_average(0, 0))


# ==========================================
# Task 9: Process multiple files safely
# ==========================================
def show_file_summary(filename):
    """Display the number of nonempty lines and approximate word count of a file."""
    try:
        with open(filename, "r", encoding="utf-8") as file:
            file_lines = file.readlines()
    except FileNotFoundError:
        print(f"File not found: {filename}")
        return None
    else:
        nonempty_count = 0
        word_count = 0
        for line in file_lines:
            if line.strip():
                nonempty_count += 1
                word_count += len(line.split())
        print(f"{filename} -> Non-empty lines: {nonempty_count}, Words: {word_count}")
        return nonempty_count, word_count


print("\n=== File Summaries ===")
show_file_summary(file_path)
show_file_summary(second_file_path)
show_file_summary(missing_file_path)


# ==========================================
# Task 10: Save and restore JSON data
# ==========================================
# Saving data in JSON format writes Python structures (lists and dictionaries)
# to disk so they remain available after the program stops and can be restored
# the next time the program runs.
with open(json_path, "w", encoding="utf-8") as file:
    json.dump(records, file, indent=4, ensure_ascii=False)

with open(json_path, "r", encoding="utf-8") as file:
    restored_records = json.load(file)

print("\n=== Restored JSON Records ===")
for record in restored_records:
    print(record)

record_count = len(restored_records)
total_value = sum(record["value"] for record in restored_records)

print(f"\nNumber of restored records: {record_count}")
print(f"Total numeric value: {total_value}")


# ==========================================
# Task 11: Remember a returning user
# ==========================================
print("\n=== User Greeting ===")
try:
    with open(username_file, "r", encoding="utf-8") as file:
        username = json.load(file)
except FileNotFoundError:
    while True:
        username = input("Enter your name: ").strip()
        if username:
            break
        print("Name cannot be empty. Please try again.")

    with open(username_file, "w", encoding="utf-8") as file:
        json.dump(username, file, ensure_ascii=False)

    print(f"Nice to meet you, {username}! Your name has been saved.")
else:
    print(f"Welcome back, {username}!")


# ==========================================
# Task 12: Refactor your program
# ==========================================
def load_records(path):
    """Load record dictionaries from a JSON file.

    Returns an empty list if the file is missing.
    """
    try:
        with open(path, "r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return []


def save_records(path, data):
    """Save a list of record dictionaries to a JSON file."""
    with open(path, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)


def collect_new_record():
    """Collect a new transport record with numeric validation.

    Returns a record dictionary, or None if the user enters 'q' to cancel.
    """
    print("\nEnter a new record (or 'q' to cancel):")
    name = input("Name: ").strip()
    if name.lower() == "q":
        return None

    category = input("Category: ").strip()
    if category.lower() == "q":
        return None

    status = input("Status: ").strip()
    if status.lower() == "q":
        return None

    while True:
        raw_value = input("Value (delay >= 0, or 'q' to cancel): ").strip()
        if raw_value.lower() == "q":
            return None
        try:
            value = float(raw_value)
            if value < 0:
                print("Value cannot be negative. Enter 0 or a positive number.")
                continue
        except ValueError:
            print("Invalid input. Please enter a valid number.")
        else:
            break

    code = input("Code: ").strip()
    if code.lower() == "q":
        return None

    return {
        "name": name,
        "category": category,
        "status": status,
        "value": value,
        "code": code,
    }


def calculate_summary(data):
    """Calculate count, total, average, min, and max for record values.

    Returns None if the records list is empty.
    """
    if not data:
        return None

    values = [item["value"] for item in data]
    count = len(values)
    total = sum(values)
    return {
        "count": count,
        "total": total,
        "average": total / count,
        "min": min(values),
        "max": max(values),
    }


def display_summary(summary):
    """Display summary statistics or a message if no records are available."""
    if summary is None:
        print("No records available")
        return

    print("\n=== Refactored Program Summary (Unit: delay) ===")
    print(f"Number of records: {summary['count']}")
    print(f"Total value: {summary['total']}")
    print(f"Average value: {summary['average']:.2f}")
    print(f"Smallest value: {summary['min']}")
    print(f"Largest value: {summary['max']}")


def main():
    """Run the refactored transport records management program."""
    loaded_records = load_records(json_path)
    print(f"\nLoaded {len(loaded_records)} record(s) from {json_path}.")

    new_record = collect_new_record()
    if new_record is not None:
        loaded_records.append(new_record)
        save_records(json_path, loaded_records)
        print("New record saved.")
    else:
        print("Adding a new record was cancelled.")

    summary = calculate_summary(loaded_records)
    display_summary(summary)


if __name__ == "__main__":
    main()
