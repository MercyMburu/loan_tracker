# loan_tracker.py
import csv
import os
import datetime

# Name of the CSV file where we store loans
FILE_NAME = "loans.csv"

def initialize_file():
    """
    Create the CSV file with headers if it does not exist yet.
    """
    try:
        with open(FILE_NAME, "x", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["LoanID", "Client", "Phone", "Amount", "DueDate", "Repaid"])
    except FileExistsError:
        # File already exists — nothing to do
        pass

def add_loan_record(loan_id, client, phone, amount, due_date):
    """
    Add a loan record to the CSV file.
    This function is useful for tests or if another program wants to add loans.
    """
    # Ensure amount is stored as number
    amount = float(amount)
    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([loan_id, client, phone, amount, due_date, 0])

def add_loan_interactive():
    """
    Ask the user for loan details and add them (interactive mode).
    """
    loan_id = input("Enter loan ID: ").strip()
    client = input("Enter client name: ").strip()
    phone = input("Enter phone number: ").strip()
    # Get valid amount
    while True:
        amt = input("Enter loan amount (numbers only): ").strip()
        try:
            amount = float(amt)
            break
        except ValueError:
            print("Please enter a valid number like 5000 or 1500.50")
    # Get valid date
    while True:
        due_date = input("Enter due date (YYYY-MM-DD): ").strip()
        try:
            datetime.date.fromisoformat(due_date)
            break
        except ValueError:
            print("Wrong format. Use YYYY-MM-DD, e.g., 2025-09-10")
    add_loan_record(loan_id, client, phone, amount, due_date)
    print("✅ Loan added successfully!")

def record_repayment_by_loanid(loan_id):
    """
    Mark loan as repaid by loan id.
    Returns True if a loan was updated, False otherwise.
    """
    updated = False
    loans = []
    with open(FILE_NAME, "r", newline="") as file:
        reader = csv.DictReader(file)
        for row in reader:
            if row["LoanID"] == loan_id and row["Repaid"] in ("0", "0.0", ""):
                row["Repaid"] = "1"
                updated = True
            loans.append(row)
    # Write back all rows
    with open(FILE_NAME, "w", newline="") as file:
        fieldnames = ["LoanID", "Client", "Phone", "Amount", "DueDate", "Repaid"]
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(loans)
    return updated

def record_repayment_interactive():
    loan_id = input("Enter loan ID to record repayment: ").strip()
    ok = record_repayment_by_loanid(loan_id)
    if ok:
        print(f"Repayment recorded for Loan ID {loan_id}")
    else:
        print("No pending loan found for that Loan ID.")

def view_loans():
    """
    Print all loans and their status.
    """
    with open(FILE_NAME, "r", newline="") as file:
        reader = csv.DictReader(file)
        print("\nAll Loans:")
        for row in reader:
            status = "Paid" if row["Repaid"] in ("1", "1.0") else "Pending"
            print(f"{row['LoanID']} - {row['Client']} - {row['Phone']} - {row['Amount']} KSh - Due {row['DueDate']} - {status}")

def view_pending_loans():
    """
    Print only loans that are still pending (not repaid).
    """
    with open(FILE_NAME, "r", newline="") as file:
        reader = csv.DictReader(file)
        print("\nPending Loans:")
        found = False
        for row in reader:
            if row["Repaid"] in ("0", "0.0", ""):
                found = True
                print(f"{row['LoanID']} - {row['Client']} - {row['Phone']} - {row['Amount']} KSh - Due {row['DueDate']}")
        if not found:
            print("No pending loans found.")

def main():
    initialize_file()
    while True:
        print("\nWelcome to Loan Repayment Tracker")
        print("1. Add Loan")
        print("2. Record Repayment")
        print("3. View All Loans")
        print("4. View Pending Loans")
        print("5. Exit")
        choice = input("Choose an option: ").strip()
        if choice == "1":
            add_loan_interactive()
        elif choice == "2":
            record_repayment_interactive()
        elif choice == "3":
            view_loans()
        elif choice == "4":
            view_pending_loans()
        elif choice == "5":
            print("Goodbye 👋")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()
