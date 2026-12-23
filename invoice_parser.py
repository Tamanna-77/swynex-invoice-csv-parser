import csv
import logging
from datetime import datetime
logging.basicConfig(filename="parser.log",level=logging.ERROR,format="%(levelname)s-%(message)s")
with open("practice-data.csv","r")as file:
    data=csv.reader(file)
    next(data)
    with open("valid_invoices.csv","w",newline="")as output_file:
        writer=csv.writer(output_file)
        writer.writerow([
            "invoice_id",
            "date",
            "customer_code",
            "quantity",
            "unit_price",
            "tax_rate"
            ])
        total_counter=0
        valid_invoices=0
        invalid_invoices=0
        record_found=False
        for row in data:
            record_found=True
            if len(row)!=6:
                print("invalid number of fields")
                logging.error("invalid number of fields in invoice row:%s",row)
                
                continue

            empty_field=False
            for value in row:
                if value.strip()=="":
                    empty_field=True
                    break
            if empty_field:
                print("Empty field found")
                logging.error("empty field found in invoice row:%s",row)
                
                continue
            invoice_id=row[0]
            date=row[1]
            customer_code=row[2]
            try:


                datetime.strptime(date,"%Y-%m-%d")
                quantity=int(row[3])
                unit_price=float(row[4])
                tax_rate=float(row[5])
            except ValueError:
                print("invalid input data")
                logging.error("invalid numeric data in invoice %s",invoice_id)
                invalid_invoices=invalid_invoices+1
                continue
            
            valid_invoices=valid_invoices+1
            
            
            writer.writerow(row)
            print(invoice_id,date,customer_code,quantity,unit_price,tax_rate)
        total_counter=invalid_invoices+valid_invoices

        print("total invoice:",total_counter)
        print("valid invoice:",valid_invoices)
        print("invalid invoice:",invalid_invoices)


        
        if record_found == False:
            print("no invoice records found")
        