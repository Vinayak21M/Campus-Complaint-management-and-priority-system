# Campus Complaint Management and Priority System Project

# By: 
#   Member 1 - Vinayak Mishra | S26CSEU2189    (Leader)
#   Member 2 - Devraj         | S26CSEU2187
#   Member 3 - Rohit          | S26CSEU2186

# Libraries used: csv, datetime (built in)

import csv
from datetime import datetime

FILE_NAME = "complaints.csv"
FIELDS = ["id", "date", "category", "location", "description", "urgency", "affects_many", "status"]

# tuples and a set (these never change)
CATEGORIES = ("Wi-Fi", "AC/Fan", "Hostel maintenance", "Classroom equipment", "Electricity",
              "Water supply", "Cleanliness", "Security issues", "Mess problems")
URGENCY = ("High", "Medium", "Low")
STATUSES = ("Pending", "In Progress", "Resolved")
ESSENTIAL = {"Wi-Fi", "Electricity", "Water supply"}
POINTS = {"High": 30, "Medium": 15, "Low": 5}    # dictionary: points for each urgency

def load_complaints():
    complaints = []
    try:
        with open(FILE_NAME, "r", newline="") as file:
            for row in csv.DictReader(file):
                complaints.append(row)
    except FileNotFoundError:
        pass                       # first time running, no file yet
    return complaints

def save_complaints(complaints):
    with open(FILE_NAME, "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(complaints)

def ask_text(message):
    # keeps asking until the user types something
    while True:
        text = input(message).strip()
        if text != "":
            return text
        print("This cannot be empty. Try again.")

def ask_choice(message, options):
    # shows numbered options and returns the one the user picked
    for i in range(len(options)):
        print(str(i + 1) + ".", options[i])
    while True:
        try:
            number = int(input(message))
            if 1 <= number <= len(options):
                return options[number - 1]
            print("Enter a number between 1 and", len(options))
        except ValueError:
            print("That is not a number. Try again.")

def calculate_priority(c):
    # rule based score (maximum = 70)
    score = POINTS[c["urgency"]]
    if c["affects_many"] == "yes":
        score += 20
    if c["category"] in ESSENTIAL:
        score += 20
    return score

def show_complaint(c):
    print("ID", c["id"], "|", c["category"], "|", c["location"], "|", c["description"])
    print("    Urgency:", c["urgency"], "| Status:", c["status"], "| Score:", calculate_priority(c))

def add_complaint(complaints):
    print("\n--- Submit a Complaint ---")
    complaint = {
        "id": str(101 + len(complaints)),
        "date": datetime.now().strftime("%d-%m-%Y %H:%M"),
        "category": ask_choice("Category number: ", CATEGORIES),
        "location": ask_text("Location (e.g. Hostel Block B): "),
        "description": ask_text("Description: "),
        "urgency": ask_choice("Urgency number: ", URGENCY),
        "affects_many": ask_choice("Does it affect many students? ", ("yes", "no")),
        "status": "Pending"
    }
    complaints.append(complaint)
    save_complaints(complaints)
    print("Complaint submitted! ID:", complaint["id"], "| Priority score:", calculate_priority(complaint))

def view_all(complaints):
    print("\n--- All Complaints ---")
    for c in complaints:
        show_complaint(c)
    if len(complaints) == 0:
        print("No complaints yet.")

def show_priority_queue(complaints):
    print("\n--- PRIORITY QUEUE (highest first) ---")
    open_ones = []
    for c in complaints:
        if c["status"] != "Resolved":
            open_ones.append(c)
    open_ones.sort(key=calculate_priority, reverse=True)    # biggest score first
    for i in range(len(open_ones)):
        print(str(i + 1) + ".", end=" ")
        show_complaint(open_ones[i])
    if len(open_ones) == 0:
        print("No open complaints.")

def update_status(complaints):
    print("\n--- Update Status (Admin) ---")
    cid = ask_text("Enter complaint ID: ")
    for c in complaints:
        if c["id"] == cid:
            c["status"] = ask_choice("New status number: ", STATUSES)
            save_complaints(complaints)
            print("Status updated.")
            return
    print("Complaint ID not found.")

def show_statistics(complaints):
    print("\n--- Statistics ---")
    if len(complaints) == 0:
        print("No data yet.")
        return
    status_count = {"Pending": 0, "In Progress": 0, "Resolved": 0}
    category_count = {}
    for c in complaints:
        status_count[c["status"]] += 1
        category_count[c["category"]] = category_count.get(c["category"], 0) + 1
    print("Total complaints:", len(complaints))
    for status in STATUSES:
        print(status + ":", status_count[status])
    print("Most common issue:", max(category_count, key=category_count.get))
    print("Resolution rate:", round(status_count["Resolved"] / len(complaints) * 100, 1), "%")

def main():
    complaints = load_complaints()
    while True:
        print("\n===== Campus Complaint Management System =====\n1. Submit a complaint\n"
              "2. View all complaints\n3. View priority queue\n"
              "4. Update complaint status (admin)\n5. Show statistics\n6. Exit")
        choice = input("Enter your choice: ").strip()
        if choice == "1":
            add_complaint(complaints)
        elif choice == "2":
            view_all(complaints)
        elif choice == "3":
            show_priority_queue(complaints)
        elif choice == "4":
            update_status(complaints)
        elif choice == "5":
            show_statistics(complaints)
        elif choice == "6":
            print("Thank you! Bye.")
            break
        else:
            print("Invalid choice. Enter a number from 1 to 6.")

main()