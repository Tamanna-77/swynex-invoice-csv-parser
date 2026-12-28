# Swynex Technologies – Task 2

## Project: Automate Validation

### Project Objective
The objective of this project is to validate invoice quantities, reject invalid records, and calculate invoice totals accurately using Python Decimal arithmetic.

### Technologies Used
- Python
- CSV
- Decimal

### Validation Rules
1. Quantity must be greater than zero.
2. Zero quantity is rejected.
3. Negative quantity is rejected.
4. Only valid invoices are saved.

### Invoice Calculation
1. Tax Amount = Unit Price × Tax Rate / 100
2. Total Amount = Unit Price + Tax Amount
3. Final Amount = Total Amount × Quantity

### Testing Results
- TEST001: Quantity 5 – Accepted.
- TEST002: Quantity 0 – Rejected.
- TEST003: Quantity -3 – Rejected.

The original input file contained 160 records, and all 160 passed quantity validation.

### Conclusion
The project successfully automates invoice quantity validation and calculates invoice totals using Decimal arithmetic.
