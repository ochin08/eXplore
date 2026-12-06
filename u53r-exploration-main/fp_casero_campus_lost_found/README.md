Youtube Link: https://youtu.be/oACOn0OeGfw

Campus Lost and Found System

A console-based Python application for managing lost and found item records within a campus.

1. Project Overview

The Campus Lost and Found System is a programming project developed for the Fundamentals of Programming course. It provides a simple way to record, view, search, update, and manage information about lost and found items.

The system uses a CSV file to store records and a text file to maintain an activity log.

Problem Statement

Managing lost and found items manually can make it difficult to organize records, locate specific items, and track changes. This system provides a centralized, file-based approach to managing item information.

Intended Users

- Students who report lost or found belongings.
- Authorized campus personnel who manage lost and found records.

Sustainable Development Goal

SDG 12 – Responsible Consumption and Production (Proposed Alignment)

The project supports responsible consumption by helping people recover and reuse belongings instead of unnecessarily replacing lost items.

2. Features

The system includes the following features:

- F1 – Add New Item: Create a new lost or found item record.
- F2 – View All Items: Display all available records in a formatted table.
- F3 – Search Items: Search by item name, category, location, or status using case-insensitive partial matching.
- F4 – Update Item: Modify selected information in an existing record.
- F5 – Delete Item: Remove a record after explicit user confirmation.
- F6 – Generate Summary Report: Display the total number of records, item counts by status, and total estimated value.
- F7 – Data Validation and Protection: Validate input, prevent duplicate item IDs, and preserve damaged CSV files before entering read-only recovery mode.
- F8 – File Storage and Activity Logging: Save records in CSV format and record system activities in a text log.

3. Technologies and Requirements

- Programming Language: Python
- Minimum Python Version: Python 3.12+
- Storage: CSV
- Dependencies: Python Standard Library Only

The project uses standard Python modules, including:

- "csv"
- "datetime"
- "math"
- "pathlib"
- "re"
- "shutil"
- "tempfile"

No third-party packages are required.

4. Project Structure

fp_casero_campus_lost_found/
│
├── main.py
├── README.md
│
├── data/
│   ├── records.csv
│   └── activity_log.txt
│
└── docs/
    ├── design_document.md
    ├── test_plan.md
    └── dev_log.md

5. Installation and Setup

Step 1: Install Python

Install Python 3.12 or a newer compatible version.

Verify the installation:

```
python --version
```

Step 2: Open the Project Directory

Open a terminal or command prompt and navigate to the project folder:

```
cd fp_casero_campus_lost_found
```

Step 3: Run the Program

Execute the main Python file:

```
python main.py
``` 

No additional package installation is necessary.

6. Main Menu

After starting the program, the following menu is displayed:

=============================================
                 MAIN MENU
=============================================
1. Add New Item
2. View All Items
3. Search Items
4. Update Item
5. Delete Item
6. Generate Summary Report
7. Save and Exit
=============================================

Select an option by entering its corresponding number.

7. Data Storage

The application stores its records in:

"data/records.csv"

CSV Fields

| Field           | Description                               |
|-----------------|-------------------------------------------|
| item_id         | Unique item identifier                    |
| item_name       | Name of the item                          |
| category        | Item category                             |
| location        | Location where the item was lost or found |
| date_reported   | Date the item was reported                |
| status          | Lost, Found, or Claimed                   |
| estimated_value | Optional estimated item value             |
| contact_email   | Optional contact email address            |

Record Validation Rules

- Item IDs must follow the "ITM-0000" format.
- Required fields cannot be empty.
- Dates must use the "YYYY-MM-DD" format and represent valid calendar dates.
- Status must be "Lost", "Found", or "Claimed".
- Estimated value must be numeric, finite, and nonnegative when provided.
- Contact email must follow the application's email-format validation when provided.
- Duplicate item IDs are not allowed.

Activity Log

System activities are recorded in:

"data/activity_log.txt"

The log records events such as program startup, adding, updating, deleting, and exiting.

8. Data Protection and Recovery

The application includes basic file-protection mechanisms:

- Records are saved through a temporary CSV file followed by file replacement.
- Existing records are restored in memory if an update or deletion cannot be saved.
- A damaged CSV file is preserved through a backup attempt before recovery.
- The application enters read-only recovery mode when the CSV cannot be safely loaded.
- Adding, updating, and deleting records are disabled in read-only recovery mode.

9. Limitations

- The application runs through a command-line or terminal interface.
- Records are stored locally in CSV format.
- The system does not provide online or multi-user synchronization.
- The application does not include user authentication or role-based access.
- Contact email addresses are stored as record information; the system does not send emails.
- Summary reports are displayed in the terminal and are not exported as separate report files.

10. Sources and Acknowledgments

- Python 3 Documentation: https://docs.python.org/3/
- Python Standard Library Documentation: https://docs.python.org/3/library/
- Fundamentals of Programming course project instructions.
- Project source code developed for the Campus Lost and Found System.

---

Project Information

Course: Fundamentals of Programming
Project: Campus Lost and Found System
Language: Python 3.12+
Storage: CSV
Dependencies: Python Standard Library Only