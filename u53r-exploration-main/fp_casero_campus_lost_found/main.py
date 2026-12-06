

"""
Campus Lost and Found System
Fundamentals of Programming Project

Python Version: 3.12+
Storage: CSV
Dependencies: Python Standard Library Only
"""

import csv
import math
import re
import shutil
import tempfile

from datetime import datetime
from pathlib import Path


# ============================================================
# 1. CONSTANTS AND CONFIGURATION
# ============================================================

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"

CSV_FILE = DATA_DIR / "records.csv"
LOG_FILE = DATA_DIR / "activity_log.txt"

CSV_FIELDS = [
    "item_id",
    "item_name",
    "category",
    "location",
    "date_reported",
    "status",
    "estimated_value",
    "contact_email",
]

REQUIRED_FIELDS = {
    "item_id",
    "item_name",
    "category",
    "location",
    "date_reported",
    "status",
}

VALID_STATUSES = ("Lost", "Found", "Claimed")

SEARCH_FIELDS = (
    "item_name",
    "category",
    "location",
    "status",
)

ITEM_ID_PATTERN = r"ITM-[0-9]{4}"

EMAIL_PATTERN = (
    r"[A-Za-z0-9._%+-]+"
    r"@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"
)

UPDATE_FIELDS = {
    "1": ("item_name", "Item Name"),
    "2": ("category", "Category"),
    "3": ("location", "Location"),
    "4": ("date_reported", "Date Reported"),
    "5": ("status", "Status"),
    "6": ("estimated_value", "Estimated Value"),
    "7": ("contact_email", "Contact Email"),
}


# ============================================================
# 2. VALIDATION FUNCTIONS
# ============================================================

def validate_record_data(record):
    """
    Validate and normalize all fields of an item record.

    Returns:
        A tuple containing validation status, error message,
        and the normalized record.
    """

    normalized = {}

    for field in CSV_FIELDS:
        value = str(record.get(field, "") or "").strip()
        normalized[field] = value

    # Required field validation
    for field in REQUIRED_FIELDS:
        if not normalized[field]:
            return False, f"{field} cannot be empty.", None

    # Item ID validation using re.fullmatch()
    item_id = normalized["item_id"].upper()

    if not re.fullmatch(ITEM_ID_PATTERN, item_id):
        return False, "Item ID must follow ITM-0000 format.", None

    normalized["item_id"] = item_id

    # Item name, category, and location
    for field in ("item_name", "category", "location"):
        if not normalized[field]:
            return False, f"{field} cannot be empty.", None

    # Real calendar date validation
    date_text = normalized["date_reported"]

    try:
        parsed_date = datetime.strptime(date_text, "%Y-%m-%d")

        if parsed_date.strftime("%Y-%m-%d") != date_text:
            return False, "Date must use YYYY-MM-DD format.", None

    except ValueError:
        return False, "Enter a valid calendar date (YYYY-MM-DD).", None

    # Status validation
    status = normalized["status"].casefold()

    status_lookup = {
        allowed.casefold(): allowed
        for allowed in VALID_STATUSES
    }

    if status not in status_lookup:
        return False, "Status must be Lost, Found, or Claimed.", None

    normalized["status"] = status_lookup[status]

    # Estimated value validation
    value_text = normalized["estimated_value"]

    if value_text == "":
        normalized["estimated_value"] = None

    else:
        try:
            estimated_value = float(value_text)

            if not math.isfinite(estimated_value):
                return False, "Estimated value must be a finite number.", None

            if estimated_value < 0:
                return False, "Estimated value cannot be negative.", None

            normalized["estimated_value"] = estimated_value

        except ValueError:
            return False, "Estimated value must be numeric.", None

    # Optional email validation using re.fullmatch()
    email = normalized["contact_email"]

    if email and not re.fullmatch(EMAIL_PATTERN, email):
        return False, "Enter a valid-looking email address.", None

    return True, "", normalized


# ============================================================
# 3. ACTIVITY LOGGING
# ============================================================

def log_activity(action, item_id="", *details):
    """
    Append a timestamped activity to the activity log.

    Additional details are accepted through *args.
    """

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    detail_text = " | ".join(str(detail) for detail in details)

    log_entry = (
        f"[{timestamp}] {action} | "
        f"Item ID: {item_id} | {detail_text}\n"
    )

    try:
        DATA_DIR.mkdir(parents=True, exist_ok=True)

        with LOG_FILE.open("a", encoding="utf-8") as file:
            file.write(log_entry)

        return True

    except OSError as error:
        print(f"Warning: Unable to write activity log: {error}")
        return False


# ============================================================
# 4. CSV FILE HANDLING
# ============================================================

def preserve_damaged_csv():
    """
    Preserve a damaged CSV file before recovery.

    Returns the backup path when successful.
    """

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    backup_file = CSV_FILE.with_name(
        f"records_corrupt_{timestamp}.bak"
    )

    try:
        shutil.copy2(CSV_FILE, backup_file)
        return backup_file

    except OSError:
        return None


def load_records():
    """
    Load records from CSV.

    Returns:
        A tuple containing the records list and a boolean
        indicating whether the CSV storage is safe to modify.
    """

    records = []

    DATA_DIR.mkdir(parents=True, exist_ok=True)

    if not CSV_FILE.exists():
        print("CSV file not found.")
        print("Starting with an empty record collection.")

        return records, True

    try:
        with CSV_FILE.open(
            "r",
            newline="",
            encoding="utf-8-sig",
        ) as file:

            reader = csv.DictReader(file, strict=True)

            if reader.fieldnames != CSV_FIELDS:
                raise ValueError("CSV header does not match the required schema.")

            seen_ids = set()

            for row_number, row in enumerate(reader, start=2):

                if None in row:
                    raise ValueError(
                        f"Extra CSV columns detected at row {row_number}."
                    )

                valid, error_message, normalized = (
                    validate_record_data(row)
                )

                if not valid:
                    raise ValueError(
                        f"Invalid record at row {row_number}: "
                        f"{error_message}"
                    )

                item_id = normalized["item_id"]

                if item_id in seen_ids:
                    raise ValueError(
                        f"Duplicate Item ID at row {row_number}: {item_id}"
                    )

                seen_ids.add(item_id)
                records.append(normalized)

        print(f"Successfully loaded {len(records)} record(s).")

        return records, True

    except (OSError, csv.Error, UnicodeError, ValueError) as error:

        print("\nERROR: The CSV file could not be loaded safely.")
        print(f"Details: {error}")

        backup = preserve_damaged_csv()

        if backup:
            print(f"Original file preserved. Backup: {backup.name}")
        else:
            print("The original file has not been overwritten.")

        print("Starting in read-only recovery mode.")
        print("Existing records will not be modified or overwritten.")

        return [], False


def save_records(records):
    """
    Save records using a temporary file and atomic replacement.

    Returns True when saving succeeds, otherwise False.
    """

    temporary_path = None

    try:
        DATA_DIR.mkdir(parents=True, exist_ok=True)

        with tempfile.NamedTemporaryFile(
            mode="w",
            newline="",
            encoding="utf-8",
            dir=DATA_DIR,
            prefix=".records_",
            suffix=".tmp",
            delete=False,
        ) as temporary_file:

            temporary_path = Path(temporary_file.name)

            writer = csv.DictWriter(
                temporary_file,
                fieldnames=CSV_FIELDS,
            )

            writer.writeheader()

            for record in records:

                row = record.copy()

                value = row["estimated_value"]

                if value is None:
                    row["estimated_value"] = ""
                else:
                    row["estimated_value"] = f"{value:.2f}"

                writer.writerow(row)

        temporary_path.replace(CSV_FILE)

        return True

    except (OSError, csv.Error) as error:

        print(f"ERROR: Unable to save records: {error}")

        return False

    finally:

        if temporary_path is not None and temporary_path.exists():

            try:
                temporary_path.unlink()
            except OSError:
                pass


# ============================================================
# 5. DISPLAY AND FORMATTING FUNCTIONS
# ============================================================

def format_table(headers, rows, *column_widths):
    """
    Format table columns using optional custom widths.

    The *column_widths argument allows different table layouts.
    """

    if column_widths and len(column_widths) != len(headers):
        raise ValueError("Number of widths must match number of headers.")

    if not column_widths:

        widths = []

        for index, header in enumerate(headers):

            maximum = len(header)

            for row in rows:
                maximum = max(maximum, len(str(row[index])))

            widths.append(min(maximum, 30))

    else:
        widths = list(column_widths)

    separator = "-+-".join("-" * width for width in widths)

    output = []

    header_line = " | ".join(
        f"{header:<{width}}"
        for header, width in zip(headers, widths)
    )

    output.append(header_line)
    output.append(separator)

    for row in rows:

        formatted_cells = []

        for value, width in zip(row, widths):

            text = str(value)

            if len(text) > width:
                text = text[:width - 3] + "..."

            formatted_cells.append(f"{text:<{width}}")

        output.append(" | ".join(formatted_cells))

    return "\n".join(output)


def display_records(records):
    """
    Display records in an aligned table with row numbers.
    """

    if not records:
        print("\nNo records available.")
        return

    headers = [
        "No.",
        "Item ID",
        "Item Name",
        "Category",
        "Location",
        "Date Reported",
        "Status",
        "Est. Value",
        "Contact Email",
    ]

    rows = []

    for number, record in enumerate(records, start=1):

        value = record["estimated_value"]

        if value is None:
            value_text = "Unknown"
        else:
            value_text = f"{value:.2f}"

        rows.append([
            number,
            record["item_id"],
            record["item_name"],
            record["category"],
            record["location"],
            record["date_reported"],
            record["status"],
            value_text,
            record["contact_email"] or "N/A",
        ])

    print()

    print(format_table(
        headers,
        rows,
        4, 12, 20, 18, 20, 14, 10, 12, 28
    ))

    print(f"\nTotal displayed records: {len(records)}")


# ============================================================
# 6. ADD ITEM
# ============================================================

def add_item(records, storage_writable=True):
    """
    Collect, validate, and save a new lost-and-found record.
    """

    print("\n========== ADD NEW ITEM ==========")

    if not storage_writable:
        print("Adding records is disabled because CSV storage is damaged.")
        return

    candidate = {}

    for field in CSV_FIELDS:

        prompts = {
            "item_id": "Item ID (ITM-0001): ",
            "item_name": "Item Name: ",
            "category": "Category: ",
            "location": "Location: ",
            "date_reported": "Date Reported (YYYY-MM-DD): ",
            "status": "Status (Lost/Found/Claimed): ",
            "estimated_value": "Estimated Value (optional): ",
            "contact_email": "Contact Email (optional): ",
        }

        candidate[field] = input(prompts[field]).strip()

    valid, error_message, normalized = validate_record_data(candidate)

    if not valid:
        print(f"\nValidation failed: {error_message}")
        return

    # Reject duplicate IDs
    for record in records:

        if record["item_id"] == normalized["item_id"]:
            print("Error: Duplicate Item ID.")
            return

    records.append(normalized)

    if not save_records(records):

        records.pop()

        print("The new record was not added.")
        return

    log_activity(
        "ADD",
        normalized["item_id"],
        normalized["item_name"],
        normalized["location"],
    )

    print("\nItem successfully added!")


# ============================================================
# 7. VIEW ALL ITEMS
# ============================================================

def view_all_items(records):
    """
    Display every stored lost-and-found record.
    """

    print("\n========== ALL LOST AND FOUND ITEMS ==========")

    display_records(records)


# ============================================================
# 8. SEARCH ITEMS
# ============================================================

def search_items(records):
    """
    Search records by item name, category, location, or status.

    Searching is case-insensitive and supports partial matches.
    """

    print("\n========== SEARCH ITEMS ==========")

    keyword = input("Enter search keyword: ").strip().casefold()

    if not keyword:
        print("Search keyword cannot be empty.")
        return

    # Meaningful list comprehension
    results = [
        record
        for record in records
        if any(
            keyword in record[field].casefold()
            for field in SEARCH_FIELDS
        )
    ]

    if not results:
        print("\nNo matching records found.")
        return

    print(f"\nFound {len(results)} matching record(s).")

    display_records(results)


# ============================================================
# 9. UPDATE ITEM
# ============================================================

def update_item(records, storage_writable=True):
    """
    Find and update an existing record.

    The original record is restored if saving fails.
    """

    print("\n========== UPDATE ITEM ==========")

    if not storage_writable:
        print("Updating records is disabled because CSV storage is damaged.")
        return

    item_id = input("Enter Item ID to update: ").strip().upper()

    record_index = None

    for index, record in enumerate(records):

        if record["item_id"] == item_id:
            record_index = index
            break

    if record_index is None:
        print("Item not found.")
        return

    original_record = records[record_index].copy()

    print("\nCurrent Item Information:")

    display_records([original_record])

    print("\nSelect field to update:")

    for number, (_, label) in UPDATE_FIELDS.items():
        print(f"{number}. {label}")

    print("0. Cancel")

    choice = input("\nEnter your choice: ").strip()

    if choice == "0":
        print("Update cancelled.")
        return

    if choice not in UPDATE_FIELDS:
        print("Invalid update choice.")
        return

    field, label = UPDATE_FIELDS[choice]

    new_value = input(f"Enter new {label}: ").strip()

    candidate = original_record.copy()
    candidate[field] = new_value

    valid, error_message, normalized = validate_record_data(candidate)

    if not valid:
        print(f"Update failed: {error_message}")
        return

    records[record_index] = normalized

    if not save_records(records):

        records[record_index] = original_record

        print("Update was not saved. Original record restored.")
        return

    log_activity(
        "UPDATE",
        item_id,
        label,
        new_value,
    )

    print("Item successfully updated!")


# ============================================================
# 10. DELETE ITEM
# ============================================================

def delete_item(records, storage_writable=True):
    """
    Delete a record only after explicit user confirmation.

    The deleted record is restored if saving fails.
    """

    print("\n========== DELETE ITEM ==========")

    if not storage_writable:
        print("Deleting records is disabled because CSV storage is damaged.")
        return

    item_id = input("Enter Item ID to delete: ").strip().upper()

    record_index = None

    for index, record in enumerate(records):

        if record["item_id"] == item_id:
            record_index = index
            break

    if record_index is None:
        print("Item not found.")
        return

    original_record = records[record_index].copy()

    print("\nRecord selected for deletion:")

    display_records([original_record])

    while True:

        confirmation = input(
            "\nAre you sure you want to delete this record? (yes/no): "
        ).strip().casefold()

        if confirmation in ("yes", "y"):
            break

        elif confirmation in ("no", "n"):
            print("Deletion cancelled.")
            return

        else:
            print("Please enter yes or no.")
            continue

    records.pop(record_index)

    if not save_records(records):

        records.insert(record_index, original_record)

        print("Deletion was not saved. Original record restored.")
        return

    log_activity(
        "DELETE",
        item_id,
        original_record["item_name"],
    )

    print("Item successfully deleted!")


# ============================================================
# 11. SUMMARY REPORT
# ============================================================

def generate_report(records):
    """
    Generate a summary of all item records.
    """

    print("\n========== SUMMARY REPORT ==========")

    total_items = len(records)

    lost_items = 0
    found_items = 0
    claimed_items = 0

    for record in records:

        if record["status"] == "Lost":
            lost_items += 1

        elif record["status"] == "Found":
            found_items += 1

        elif record["status"] == "Claimed":
            claimed_items += 1

    estimated_total = sum(
        record["estimated_value"] or 0.0
        for record in records
    )

    statistics = {
        "Total Records": total_items,
        "Lost Items": lost_items,
        "Found Items": found_items,
        "Claimed Items": claimed_items,
        "Total Estimated Value": f"{estimated_total:.2f}",
    }

    for label, value in statistics.items():
        print(f"{label:<28}: {value}")

    print("\nReport generated successfully.")


# ============================================================
# 12. MAIN MENU
# ============================================================

def main():
    """
    Start and control the Campus Lost and Found System.
    """

    print("=" * 55)
    print("          CAMPUS LOST AND FOUND SYSTEM")
    print("=" * 55)

    records, storage_writable = load_records()

    log_activity(
        "START",
        "",
        f"Loaded {len(records)} record(s)",
    )

    if not storage_writable:
        print("\nWARNING: System is operating in read-only recovery mode.")

    while True:

        print("\n" + "=" * 45)
        print("                 MAIN MENU")
        print("=" * 45)

        print("1. Add New Item")
        print("2. View All Items")
        print("3. Search Items")
        print("4. Update Item")
        print("5. Delete Item")
        print("6. Generate Summary Report")
        print("7. Save and Exit")

        print("=" * 45)

        choice = input("Enter your choice (1-7): ").strip()

        if choice == "1":

            add_item(records, storage_writable)

        elif choice == "2":

            view_all_items(records)

        elif choice == "3":

            search_items(records)

        elif choice == "4":

            update_item(records, storage_writable)

        elif choice == "5":

            delete_item(records, storage_writable)

        elif choice == "6":

            generate_report(records)

        elif choice == "7":
            if storage_writable:
                if not save_records(records):
                    print("Unable to save records. Exit cancelled.")
                    continue

                print("\nRecords saved successfully.")
            else:
                print("\nExiting without modifying the damaged CSV file.")

            log_activity(
                "EXIT",
                "",
                "Program closed normally",
            )

            print("Thank you for using the system!")
            break
        else:

            print("Invalid menu choice. Please select 1-7.")
            continue


# ============================================================
# 13. PROGRAM ENTRY POINT
# ============================================================

if __name__ == "__main__":

    try:
        main()

    except (KeyboardInterrupt, EOFError):

        print("\nProgram interrupted by user.")
        log_activity("EXIT", "", "Program interrupted")

    except Exception as error:

        print("\nAn unexpected application error occurred.")
        print(f"Details: {error}")
        print("Please check the application data and try again.")




