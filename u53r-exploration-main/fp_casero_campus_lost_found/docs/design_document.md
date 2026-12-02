1. Project Overview

1.1 Project Title

Campus Lost and Found System

1.2 Project Description

The Campus Lost and Found System is a Python-based console application designed to help organize records of lost and found items within a school campus. It allows users to add, view, search, update, and delete item records through a menu-driven interface.

Each record contains important information such as the item ID, item name, category, location, date reported, status, estimated value, and contact email. The system uses a CSV file to store records so that the data remains available even after the program is closed. It also maintains an activity log to record important actions performed during program use.

1.3 Background of the Project

Losing personal belongings in a school environment can be inconvenient for students and other members of the campus community. Items may be misplaced in classrooms, hallways, offices, or other school facilities. When there is no organized way to record and monitor these items, finding information about them can become difficult.

The Campus Lost and Found System was developed as a simple way to organize lost and found item information. Instead of relying only on informal announcements or separate records, the application provides a centralized list where item details can be stored, searched, and updated.

The project also demonstrates how basic programming concepts can be applied to a practical situation. It uses Python functions, conditional statements, loops, data structures, input validation, and file handling to manage records.

1.4 Problem Statement

Managing information about lost and found items can be challenging when records are not organized in one place. Important details may be overlooked, records may become difficult to search, and updates may not be properly tracked.

This project aims to address the following problems:

1. Difficulty in keeping lost and found item records organized.
2. Difficulty in searching for a specific item using its details.
3. Lack of a simple way to update the status or information of an item.
4. Risk of losing recorded information when the program is closed if data is not saved properly.
5. Difficulty in tracking the activities performed while managing item records.

To address these problems, the project provides a menu-driven application that allows users to manage item records and preserve data using CSV file storage.


2. Project Scope and Limitations

2.1 Project Scope

The Campus Lost and Found System focuses on managing information about lost and found items within a school campus. It provides a simple console-based interface where users can perform different operations through a main menu.

The system includes the following features:

1. Add Item Record – Allows users to enter a new lost or found item record with the required information.
2. View Item Records – Displays the available records in an organized table.
3. Search Item Records – Allows users to search for items using information such as item name, category, location, or status.
4. Update Item Record – Allows users to modify selected details of an existing record.
5. Delete Item Record – Allows users to remove an existing record after confirmation.
6. View Reports and Statistics – Displays summary information about the stored item records.
7. Data Storage and Activity Logging – Saves item records in a CSV file and records important system activities in a text log.

Each item record contains an item ID, item name, category, location, date reported, status, estimated value, and contact email. The system also applies input validation to help prevent incomplete or incorrectly formatted records.

The application is developed using Python and its standard library. It uses local files for data storage, allowing records to remain available when the application is closed and opened again.

2.2 Project Limitations

Although the system provides basic lost and found record management, it has several limitations:

1. Console-Based Interface – The application uses a text-based interface and does not provide a graphical user interface or mobile application.
2. Local Data Storage – Records are stored in local CSV and text files. The application does not use an online database or cloud storage.
3. No User Authentication – The system does not include user accounts, login credentials, or role-based access.
4. No Automatic Notifications – The application does not send email, SMS, or other notifications when an item is added, updated, or found.
5. No Ownership Verification – The system only stores item information. It does not verify whether a person is the actual owner of an item.
6. Single Local Application – The project is designed for local use and does not support real-time access or simultaneous record management by multiple users.
7. Manual Record Entry – Users must manually enter and update item information. The system does not automatically detect lost or found belongings.

These limitations define the current scope of the project. The application is intended as a basic record management solution and may be improved in the future with additional features such as a graphical interface, user authentication, database integration, and notification support.


3. Data Design and Record Structure

3.1 Record Fields

Each item in the Campus Lost and Found System is represented by a record containing eight fields. These fields store the information needed to identify and manage a lost or found item.

| Field Name      | Data Type     | Required | Description                                                                           |
|-----------------|---------------|----------|---------------------------------------------------------------------------------------|
| item_id         | String (str)  | Yes      | Unique identifier assigned to each item. Uses the ITM-0000 format.                    |
| item_name       | String (str)  | Yes      | Name or description of the item.                                                      |
| category        | String (str)  | Yes      | Classification of the item, such as Electronics, Accessories, or Personal Belongings. |
| location        | String (str)  | Yes      | Place where the item was lost or found.                                               |
| date_reported   | String (str)  | Yes      | Date when the item was reported, using YYYY-MM-DD format.                             |
| status          | String (str)  | Yes      | Current status of the item: Lost, Found, or Claimed.                                  |
| estimated_value | Float (float) | No       | Estimated monetary value of the item. It may be left blank if unknown.                |
| contact_email   | String (str)  | No       | Email address associated with the item report.                                        |

The "item_id" field serves as the unique identifier of each record. Duplicate item IDs are not allowed. The "estimated_value" field is converted into a numeric value when provided, while an empty value is treated as unknown.

3.2 Data Structures

The system uses a list of dictionaries as its main in-memory data structure.

- List – Holds all item records. It allows the program to store multiple records and iterate through them when displaying, searching, updating, deleting, and generating reports.
- Dictionary – Represents an individual item record. Each field is stored as a key with its corresponding value. This makes it easier to access and modify specific information using field names.

For example, one item record may be represented as:

{
    "item_id": "ITM-0001",
    "item_name": "Black Wallet",
    "category": "Personal Belongings",
    "location": "Library",
    "date_reported": "2026-12-01",
    "status": "Lost",
    "estimated_value": 350.0,
    "contact_email": "student@example.com"
}

The list allows the application to manage multiple dictionaries, with each dictionary representing one item.

3.3 Data Storage

The system uses a CSV (Comma-Separated Values) file named "records.csv" to store item records permanently.

The CSV file contains a header row with the field names followed by the item records. When the application starts, it reads the saved records and loads them into the program's list. When changes are made, the updated records are saved back to the CSV file.

The application also uses a text file named "activity_log.txt" to record important actions. Each log entry includes a timestamp, action, item ID when applicable, and additional details.

These files allow the application to preserve records and maintain a history of important activities between program sessions.


4. Validation Rules

The Campus Lost and Found System applies input validation to make sure that item records contain acceptable information before they are saved. It checks required fields, formats, allowed values, and numeric input.

4.1 Field Validation Rules

| Field           | Validation Rule                                                           | Valid Example       | Invalid Example |
|-----------------|---------------------------------------------------------------------------|---------------------|-----------------|
| item_id         | Required. Must follow the ITM-0000 format and must be unique.             | ITM-0001            | ITEM-001        |
| item_name       | Required. Must not be empty.                                              | Black Wallet        | Blank input     |
| category        | Required. Must not be empty.                                              | Electronics         | Blank input     |
| location        | Required. Must not be empty.                                              | Library             | Blank input     |
| date_reported   | Required. Must be a valid calendar date in YYYY-MM-DD format.             | 2026-12-01          | 2026-02-30      |
| status          | Required. Must be Lost, Found, or Claimed.                                | Found               | Missing         |
| estimated_value | Optional. Must be numeric and cannot be negative. Blank input is allowed. | 350.00              | -50 or abc      |
| contact_email   | Optional. If provided, it must follow the accepted email format.          | student@example.com | student@        |

4.2 Regular Expression Validation

The system uses Python's "re.fullmatch()" function to validate the item ID and contact email fields.

1. Item ID Pattern

ITEM_ID_PATTERN = r"ITM-[0-9]{4}"

This pattern requires the ID to begin with "ITM-", followed by exactly four digits.

- Valid: "ITM-0001"
- Valid: "ITM-1234"
- Invalid: "ITM-123"
- Invalid: "ITEM-0001"

2. Contact Email Pattern

EMAIL_PATTERN = (
    r"[A-Za-z0-9._%+-]+"
    r"@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"
)

This pattern checks whether the supplied email has a recognizable structure consisting of a username, an "@" symbol, a domain, and an extension.

- Valid: "student@example.com"
- Valid: "user123@mail.org"
- Invalid: "student@"
- Invalid: "@example.com"

The contact email field is optional. The pattern is only checked when an email address is provided.

4.3 Additional Validation Rules

Aside from regular expressions, the application applies the following validation rules:

1. Required Fields – The item ID, item name, category, location, date reported, and status must not be empty.
2. Unique Item ID – An item ID that already exists in the records cannot be added again.
3. Date Validation – The date must follow the YYYY-MM-DD format and represent a valid calendar date.
4. Status Validation – The system accepts only Lost, Found, and Claimed as item statuses. The input is normalized to the accepted capitalization.
5. Numeric Value Validation – The estimated value must be a valid, finite number and must not be negative. A blank value is allowed when the estimated value is unknown.
6. Text Input Cleaning – Text inputs are stripped of unnecessary leading and trailing spaces before validation.

These rules help maintain consistent and reliable item records throughout the application.


6. Main Program Flowchart

The flowchart below shows the main program flow of the Campus Lost and Found System. It illustrates how the system loads records, displays the menu, processes user selections, handles invalid choices, and saves records before exiting.

flowchart TD
    A([Start]) --> B[Load records from CSV]
    B --> C[Check storage status]
    C --> D[Log START activity]
    D --> E{Is storage writable?}

    E -- No --> F[Display read-only warning]
    E -- Yes --> G[Display main menu]
    F --> G

    G --> H[/Enter menu choice/]
    H --> I{Selected option}

    I -- "1 - Add Item" --> J[Add new item]
    I -- "2 - View Items" --> K[Display all items]
    I -- "3 - Search Items" --> L[Search records]
    I -- "4 - Update Item" --> M[Update existing item]
    I -- "5 - Delete Item" --> N[Delete item after confirmation]
    I -- "6 - Generate Report" --> O[Display summary statistics]
    I -- "7 - Save and Exit" --> P{Is storage writable?}
    I -- Invalid --> Q[Display invalid choice message]

    J --> G
    K --> G
    L --> G
    M --> G
    N --> G
    O --> G
    Q --> G

    P -- Yes --> R[Save records to CSV]
    P -- No --> T[Log EXIT activity]

    R --> S{Was saving successful?}
    S -- No --> U[Display save error and cancel exit]
    S -- Yes --> T

    U --> G
    T --> V[Display exit message]
    V --> W([End])


7. Function Table

The Campus Lost and Found System is divided into several functions. Each function has a specific responsibility, such as validating records, handling CSV files, displaying information, and managing user operations.

| Function Name            | Parameters                          | Return Value                                                   | Purpose                                                                                               |
|--------------------------|-------------------------------------|----------------------------------------------------------------|-------------------------------------------------------------------------------------------------------|
| "validate_record_data()" | "record"                            | Tuple: validation status, error message, and normalized record | Validates and normalizes all item record fields.                                                      |
| "log_activity()"         | "action", "item_id=""", "*details"  | "True" if logging succeeds; otherwise "False"                  | Records timestamped system activities in the activity log.                                            |
| "preserve_damaged_csv()" | None                                | Backup file path if successful; otherwise "None"               | Creates a backup of a damaged CSV file before recovery.                                               |
| "load_records()"         | None                                | Tuple: records list and storage status ("True" or "False")     | Loads and validates item records from the CSV file.                                                   |
| "save_records()"         | "records"                           | "True" if saving succeeds; otherwise "False"                   | Saves records to the CSV file using a temporary file and replacement.                                 |
| "format_table()"         | "headers", "rows", "*column_widths" | Formatted table string                                         | Creates an aligned text table using the given headers, rows, and optional column widths.              |
| "display_records()"      | "records"                           | None                                                           | Displays item records in an organized table with row numbers.                                         |
| "add_item()"             | "records", "storage_writable=True"  | None                                                           | Collects, validates, and saves a new lost-and-found record.                                           |
| "view_all_items()"       | "records"                           | None                                                           | Displays all available item records.                                                                  |
| "search_items()"         | "records"                           | None                                                           | Searches records by item name, category, location, or status using case-insensitive partial matching. |
| "update_item()"          | "records", "storage_writable=True"  | None                                                           | Finds and updates an existing item record after validation.                                           |
| "delete_item()"          | "records", "storage_writable=True"  | None                                                           | Deletes an item record after user confirmation.                                                       |
| "generate_report()"      | "records"                           | None                                                           | Generates summary statistics about the stored item records.                                           |
| "main()"                 | None                                | None                                                           | Controls the main menu, calls the selected functions, and manages the program's execution.            |