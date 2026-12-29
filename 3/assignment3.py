import json

RECORDS_TXT = "records.txt"
SCHEDULE_TXT = "cinema_schedule.txt"
SUMMARY_TXT = "summary.txt"
DATA_JSON = "records.json"
USERNAME_FILE = "username.json"

try:
    with open(RECORDS_TXT, "r", encoding="utf-8") as file:
        pass
except FileNotFoundError:
    initial_records_text = (
        "Alina; comedy; confirmed; 2500; COM-101\n"
        "Daniyar; action; confirmed; 3500; ACT-102\n"
        "Madina; drama; cancelled; 1800; DRA-103\n"
        "Timur; sci-fi; confirmed; 4200; SCI-104\n"
        "Alina; action; cancelled; 2000; ACT-105\n"
        "Sanzhar; comedy; confirmed; 1500; COM-106\n"
        "Timur; drama; cancelled; 2800; DRA-107\n"
        "Daniyar; sci-fi; confirmed; 4500; SCI-108\n"
        "Madina; comedy; cancelled; 2500; COM-109\n"
        "Alina; drama; confirmed; 3500; DRA-110\n"
    )
    with open(RECORDS_TXT, "w", encoding="utf-8") as file:
        file.write(initial_records_text)

try:
    with open(SCHEDULE_TXT, "r", encoding="utf-8") as file:
        pass
except FileNotFoundError:
    schedule_text = (
        "Hall 1 Comedy Morning Show 10:30\n"
        "Hall 2 Action Evening Show 19:00\n"
        "Hall 3 Sci-Fi IMAX Night Show 21:45\n"
    )
    with open(SCHEDULE_TXT, "w", encoding="utf-8") as file:
        file.write(schedule_text)

print("--- TASK 1: Read Entire File ---")

with open(RECORDS_TXT, "r", encoding="utf-8") as file:
    content = file.read().rstrip()

print("=== Cinema Ticket Bookings ===")
print(content)

print("\n--- TASK 2: Read Line by Line ---")

with open(RECORDS_TXT, "r", encoding="utf-8") as file:
    number = 1
    for line in file:
        cleaned_line = line.strip()
        if cleaned_line:
            print(f"{number}. {cleaned_line}")
            number += 1

print(
    "\nExplanation: Reading a file line by line is useful for large files "
    "because it processes one line at a time instead of loading the entire "
    "file into memory at once."
)

print("\n--- TASK 3: Load Records List ---")

with open(RECORDS_TXT, "r", encoding="utf-8") as file:
    lines = file.readlines()

records = []

for line in lines:
    cleaned_line = line.strip()
    if not cleaned_line:
        continue

    parts = [field.strip() for field in cleaned_line.split(";")]
    name, category, status, value_text, code = parts

    booking = {
        "name": name,
        "category": category,
        "status": status,
        "value": float(value_text),
        "code": code,
    }
    records.append(booking)

print("Loaded cinema booking records:")
print(records)

print("\n--- TASK 4: Search File Contents ---")

search_term = input("Enter a cinema search term (name, genre, status, or code): ").strip()

if not search_term:
    print("Search term cannot be empty. Please enter a keyword.")
else:
    search_lower = search_term.lower()
    found = False

    with open(RECORDS_TXT, "r", encoding="utf-8") as file:
        for line in file:
            cleaned_line = line.strip()
            if cleaned_line and search_lower in cleaned_line.lower():
                print(cleaned_line)
                found = True

    if not found:
        print("No matching records")

print("\n--- TASK 5: Write Summary File ---")

record_count = len(records)
ticket_prices = [booking["value"] for booking in records]

total_value = sum(ticket_prices)
min_value = min(ticket_prices)
max_value = max(ticket_prices)

with open(SUMMARY_TXT, "w", encoding="utf-8") as file:
    file.write("Cinema Ticket Bookings Summary\n")
    file.write(f"Number of bookings: {record_count}\n")
    file.write(f"Total ticket value: {total_value:.2f} tenge\n")
    file.write(f"Smallest ticket price: {min_value:.2f} tenge\n")
    file.write(f"Largest ticket price: {max_value:.2f} tenge\n")

print(f"Summary successfully written to {SUMMARY_TXT}:")
with open(SUMMARY_TXT, "r", encoding="utf-8") as file:
    print(file.read().rstrip())

print("\n--- TASK 6: Append a New Record ---")

print("Enter details for a new cinema ticket booking:")
new_name = input("Customer name: ").strip()
new_category = input("Movie genre (e.g., comedy, action, drama, sci-fi): ").strip()
new_status = input("Booking status (confirmed / cancelled): ").strip()
new_value = input("Ticket price in tenge: ").strip()
new_code = input("Booking code (e.g., ACT-111): ").strip()

new_line = f"{new_name}; {new_category}; {new_status}; {new_value}; {new_code}"

with open(RECORDS_TXT, "r", encoding="utf-8") as file:
    existing_content = file.read()

leading_newline = "\n" if existing_content and not existing_content.endswith("\n") else ""

with open(RECORDS_TXT, "a", encoding="utf-8") as file:
    file.write(f"{leading_newline}{new_line}\n")

print(f"\nUpdated {RECORDS_TXT}:")
with open(RECORDS_TXT, "r", encoding="utf-8") as file:
    print(file.read().rstrip())

print(
    "\nExplanation: Using mode 'w' instead of mode 'a' would erase all existing "
    "records in records.txt and keep only the newly added booking."
)

print("\n--- TASK 7: Append Record with Price Validation ---")

ticket_price = None

while True:
    raw_price = input("Enter ticket price in tenge (or 'q' to cancel): ").strip()

    if raw_price.lower() == "q":
        print("Cancelled. No record was appended.")
        break

    try:
        parsed_price = float(raw_price)
    except ValueError:
        print("Invalid input: please enter a numeric value (e.g., 2500) or 'q' to cancel.")
        continue

    if parsed_price < 0:
        print("Invalid input: ticket price cannot be negative. Enter 0 or a positive number.")
        continue

    ticket_price = parsed_price
    break

if ticket_price is not None:
    val_name = input("Customer name: ").strip()
    val_category = input("Movie genre: ").strip()
    val_status = input("Booking status (confirmed / cancelled): ").strip()
    val_code = input("Booking code: ").strip()

    validated_line = f"{val_name}; {val_category}; {val_status}; {ticket_price}; {val_code}"

    with open(RECORDS_TXT, "r", encoding="utf-8") as file:
        existing_content = file.read()

    leading_newline = "\n" if existing_content and not existing_content.endswith("\n") else ""

    with open(RECORDS_TXT, "a", encoding="utf-8") as file:
        file.write(f"{leading_newline}{validated_line}\n")

    print(f"Record appended: {validated_line}")

print("\n--- TASK 8: Handle Division by Zero ---")


def calculate_average(total, count):
    try:
        average = total / count
    except ZeroDivisionError:
        print("Cannot calculate an average with zero records")
        return None
    else:
        return average


avg_valid = calculate_average(total_value, record_count)
print(f"Average ({record_count} bookings): {avg_valid:.2f} tenge")

avg_empty = calculate_average(0, 0)
print("Average (0 bookings):", avg_empty)

print("\n--- TASK 9: Process Multiple Files Safely ---")


def show_file_summary(filename):
    try:
        with open(filename, "r", encoding="utf-8") as file:
            lines_list = file.readlines()
    except FileNotFoundError:
        print(f"Missing file: '{filename}' was not found. Skipping...")
    else:
        nonempty_lines = [line.strip() for line in lines_list if line.strip()]
        line_count = len(nonempty_lines)
        word_count = sum(len(line.split()) for line in nonempty_lines)
        print(
            f"File: {filename} | Nonempty lines: {line_count} | "
            f"Approximate words: {word_count}"
        )


show_file_summary(RECORDS_TXT)
show_file_summary("nonexistent_cinema.txt")
show_file_summary(SCHEDULE_TXT)

print("\n--- TASK 10: Save and Restore JSON Data ---")

with open(DATA_JSON, "w", encoding="utf-8") as file:
    json.dump(records, file, indent=4, ensure_ascii=False)

with open(DATA_JSON, "r", encoding="utf-8") as file:
    restored_records = json.load(file)

restored_count = len(restored_records)
restored_total = sum(booking["value"] for booking in restored_records)

print("Restored cinema bookings:")
print(restored_records)
print(f"Number of restored records: {restored_count}")
print(f"Total ticket value: {restored_total:.2f} tenge")

print("\n--- TASK 11: Remember a Returning User ---")

try:
    with open(USERNAME_FILE, "r", encoding="utf-8") as file:
        username = json.load(file)
except FileNotFoundError:
    while True:
        username = input("Welcome! Please enter your name: ").strip()
        if username:
            break
        print("Name cannot be empty. Please try again.")

    with open(USERNAME_FILE, "w", encoding="utf-8") as file:
        json.dump(username, file, ensure_ascii=False)

    print(f"Nice to meet you, {username}! I will remember your name next time.")
else:
    print(f"Welcome back to the Cinema Booking System, {username}!")

print("\n--- TASK 12: Refactored Cinema Booking Program ---")


def load_records(filename=DATA_JSON):
    """Load cinema booking records from JSON, or return an empty list if missing."""
    try:
        with open(filename, "r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return []


def save_records(records_list, filename=DATA_JSON):
    """Save the list of cinema booking dictionaries to a JSON file."""
    with open(filename, "w", encoding="utf-8") as file:
        json.dump(records_list, file, indent=4, ensure_ascii=False)


def collect_new_record():
    """Collect a new cinema booking with numeric validation, or return None if cancelled."""
    choice = input("Add a new cinema booking? Enter 'q' to cancel or press Enter to continue: ").strip().lower()
    if choice == "q":
        return None

    name = input("Customer name: ").strip()
    category = input("Movie genre (comedy/action/drama/sci-fi): ").strip()
    status = input("Booking status (confirmed/cancelled): ").strip()
    code = input("Booking code (e.g., COM-111): ").strip()

    while True:
        raw_price = input("Ticket price in tenge (or 'q' to cancel): ").strip()
        if raw_price.lower() == "q":
            return None
        try:
            price = float(raw_price)
        except ValueError:
            print("Invalid input: please enter a valid number or 'q' to cancel.")
            continue
        if price < 0:
            print("Invalid input: ticket price cannot be negative.")
            continue
        break

    return {
        "name": name,
        "category": category,
        "status": status,
        "value": price,
        "code": code,
    }


def calculate_summary(records_list):
    """Calculate count, total, average, minimum, and maximum ticket prices."""
    if not records_list:
        return {
            "count": 0,
            "total": 0.0,
            "average": None,
            "minimum": None,
            "maximum": None,
        }

    prices = [booking["value"] for booking in records_list]
    total = sum(prices)
    count = len(prices)

    return {
        "count": count,
        "total": total,
        "average": total / count,
        "minimum": min(prices),
        "maximum": max(prices),
    }


def display_summary(summary):
    """Display a readable cinema booking summary, or 'No records available' when empty."""
    print("\n=== Cinema Bookings Summary ===")
    if summary["count"] == 0:
        print("No records available")
        return

    print(f"Total bookings: {summary['count']}")
    print(f"Total revenue: {summary['total']:.2f} tenge")
    print(f"Average ticket price: {summary['average']:.2f} tenge")
    print(f"Minimum ticket price: {summary['minimum']:.2f} tenge")
    print(f"Maximum ticket price: {summary['maximum']:.2f} tenge")


def main():
    """Load records, optionally add one, save if updated, and print the summary."""
    saved_records = load_records()
    print(f"Loaded {len(saved_records)} cinema booking(s) from {DATA_JSON}.")

    new_record = collect_new_record()
    if new_record is not None:
        saved_records.append(new_record)
        save_records(saved_records)
        print("New booking saved.")
    else:
        print("No new booking added.")

    summary = calculate_summary(saved_records)
    display_summary(summary)


if __name__ == "__main__":
    main()

    print("\n--- Empty JSON File Check ---")
    display_summary(calculate_summary(load_records("missing_test.json")))