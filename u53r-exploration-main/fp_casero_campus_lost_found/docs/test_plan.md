Test Plan – Campus Lost and Found System

1. Testing Overview

Project Name: Campus Lost and Found System
Programming Language: Python 3.12+
Storage: CSV
Main Program: "main.py"

1.1 Testing Objectives

The purpose of this test plan is to verify that the Campus Lost and Found System works correctly and handles valid inputs, invalid inputs, boundary conditions, and file-related errors.

The testing focuses on the following functions:

- Adding new item records
- Viewing all stored records
- Searching for items
- Updating existing records
- Deleting records
- Generating summary reports
- Validating user inputs
- Loading and saving CSV data safely

1.2 Testing Environment

| Component            | Specification           |
|----------------------|-------------------------|
| Operating System     | Windows 11              |
| Programming Language | Python 3.12+            |
| Storage Format       | CSV                     |
| Main File            | main.py                 |
| Data File            | data/records.csv        |
| Activity Log         | data/activity_log.txt   |
| Dependencies         | Python Standard Library |

2. Test Cases

The following test cases are designed to check the major features and validation rules of the system.

| Test ID | Test Scenario                                 | Test Input / Setup                                                                        | Expected Result                                                                                                              | Actual Result |
|---------|-----------------------------------------------|-------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------|---------------|
| TC-01   | Add a valid item record                       | Enter a unique ID such as ITM-0099, valid item details, date, status, and optional fields | The record should be validated, saved to the CSV file, and a success message should appear                                   | Passed        |
| TC-02   | Add an item with an invalid Item ID           | Enter an ID that does not follow ITM-0000 format, such as ITEM-123                        | The system should reject the record and display a validation error                                                           | Passed        |
| TC-03   | Add an item with missing required information | Leave the Item Name field empty                                                           | The system should reject the record and indicate that the required field cannot be empty                                     | Passed        |
| TC-04   | Add an item with an invalid date              | Enter an impossible date such as 2026-02-30                                               | The system should reject the record and display a date validation error                                                      | Passed        |
| TC-05   | Add an item with an invalid status            | Enter an unsupported status such as Pending                                               | The system should reject the record and require Lost, Found, or Claimed                                                      | Passed        |
| TC-06   | Enter a negative estimated value              | Enter -100 as the estimated value                                                         | The system should reject the value because estimated value cannot be negative                                                | Passed        |
| TC-07   | Enter a valid item with optional fields empty | Leave Estimated Value and Contact Email blank while completing all required fields        | The system should accept the record and store the optional fields as empty values                                            | Passed        |
| TC-08   | Add a duplicate Item ID                       | Enter an Item ID that already exists in the records                                       | The system should reject the duplicate record and display a duplicate Item ID error                                          | Passed        |
| TC-09   | Search using a partial keyword                | Enter part of an existing item name, category, location, or status                        | The system should display matching records regardless of letter case                                                         | Passed        |
| TC-10   | Search using an empty keyword                 | Press Enter without entering a search keyword                                             | The system should display a message that the search keyword cannot be empty                                                  | Passed        |
| TC-11   | Update an existing record                     | Enter an existing Item ID and provide a valid new value for one field                     | The system should validate the new value, save the changes, and display a success message                                    | Passed        |
| TC-12   | Delete a record and cancel the operation      | Select an existing Item ID and enter "no" when asked for confirmation                     | The system should cancel the deletion and preserve the record                                                                | Passed        |
| TC-13   | Generate a summary report                     | Select menu option 6 with existing records                                                | The system should display the total records, Lost, Found, Claimed items, and total estimated value                           | Passed        |
| TC-14   | Load records when the CSV file is missing     | Temporarily rename or move "records.csv" before starting the program                      | The system should display a missing-file message and start with an empty record collection                                   | Passed        |
| TC-15   | Load a damaged CSV file                       | Use a separate test copy of the CSV file with an invalid header or malformed record       | The system should preserve the damaged file when possible and enter read-only recovery mode without overwriting the original | Passed        |

3. Test Execution Notes

1. Perform the tests using the actual "main.py" program.
2. Use unique Item IDs when testing record creation.
3. Back up "data/records.csv" before performing update, delete, missing-file, or damaged-file tests.
4. Use a separate test copy when intentionally damaging a CSV file.
5. Record the actual program behavior in the Actual Result column.
6. Mark a test as Passed only when the actual result matches the expected result.
7. If the actual result differs from the expected result, mark it as Failed and document the issue.

4. Test Result Summary

| Test Result       | Number of Test Cases |
|-------------------|----------------------|
| Passed            | 15                   |
| Failed            | 0                    |
| Pending Execution | 0                    |
| Total Test Cases  | 15                   |

5. Conclusion

The test plan covers the primary features and input validation of the Campus Lost and Found System. It also includes file-handling scenarios to verify that the program can respond safely to missing or damaged CSV data.