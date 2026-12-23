Project: Invoice CSV Parser

1.Objective:
The objective of this project is to read invoice records from a CSV file, validate the data, identify invalid records, and save valid records into a separate CSV file.


Tools and Libraries Used:
1. Python – Used to write the invoice parser.
2. CSV module – Used to read invoice records and write valid records.
3. Logging module – Used to record errors in parser.log.
4. Datetime module – Used to validate invoice dates.


2.Testing Results:

The parser was tested using three test cases:

1. Normal Input:
   Successfully processed the invoice records from practice-data.csv.

2. Empty Input:
   Displayed a message when no invoice records were available.

3. Constraint Violation:
   Rejected invalid records, logged errors, and continued processing valid records.

Final Test Result:
Total invoices: 160



3.How the Parser Works:
1. The program opens the input CSV file.
2. It reads invoice records one by one.
3. It checks whether each record has exactly six fields.
4. It checks for empty fields.
5. It validates the date and numeric values.
6. Invalid records are rejected and errors are recorded in parser.log.
7. Valid records are saved in valid_invoices.csv.
8. Finally, the program displays the total, valid, and invalid invoice counts.

4.Validation Rules:

1. Each invoice must contain exactly six fields.
2. No field should be empty.
3. The date must follow the YYYY-MM-DD format and be a valid date.
4. Quantity must be an integer.
5. Unit price must be a valid numeric value.
6. Tax rate must be a valid numeric value.


5.Testing Results:

The parser was tested using three test cases:

1. Normal Input:
   Successfully processed the invoice records from practice-data.csv.

2. Empty Input:
   Displayed a message when no invoice records were available.

3. Constraint Violation:
   Rejected invalid records, logged errors, and continued processing valid records.

Final Test Result:
Total invoices: 160
valid invoices:160
invalid invoices:0



6.Output Files:

1. valid_invoices.csv – Stores all successfully validated invoice records.
2. parser.log – Stores error messages for invalid invoice records.
3. README.txt – Contains the project explanation, validation rules, and testing results.

