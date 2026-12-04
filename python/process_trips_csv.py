import csv 
def clean_csv_trips(input_file,output_file):
    valid_rows=[]
    with open(input_file,mode="r",newline="" ) as infile:
        reader = csv.DictReader(infile)
        for row in reader:
            if row["passengers"] != "" and  int(row["passengers"])>0:
                valid_rows.append(row)
                
        with open(output_file,mode="w",newline="") as outfile:
            fieldnames = ["trip_id","route","passengers"]
            writer =csv.DictWriter(outfile,fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(valid_rows)
            
        return len(valid_rows)
saved_count =clean_csv_trips("raw_trips.csv", "clean_trips.csv")
print("Clean records count:", saved_count)
