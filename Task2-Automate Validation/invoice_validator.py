import csv
from decimal import Decimal
with open("validate_invoices.csv","w",newline="")as output_file:
    writer=csv.DictWriter(output_file,fieldnames=[

        "invoice_id",
        "quantity",
        "unit_price",
        "tax_rate",
        "final_amount"
    ])

    writer.writeheader()

    with open("Swynex_task2_automate_validation/valid_invoices.csv","r")as file:
        reader=csv.DictReader(file)
        for row in reader:
            quantity=int(row["quantity"])
            price=Decimal(row["unit_price"])
            tax_rate=Decimal(row["tax_rate"])
            if quantity<=0:
                print("invalid quantity for invoice:",row["invoice_id"])
            else:
                print("valid quantity for invoice:",row["invoice_id"])
                tax_amount=price * tax_rate/Decimal("100")
                total_amount=price+tax_amount
                final_amount=total_amount*quantity
                print("tax amount:",tax_amount)
                print("total_amount:",total_amount)
                print("invoice_id:",row["invoice_id"])
                print("final invoice amount:",final_amount)
                writer.writerow({
                    "invoice_id":row["invoice_id"],
                    "quantity":quantity,
                    "unit_price":price,
                    "tax_rate":tax_rate,
                    "final_amount":final_amount
                })
