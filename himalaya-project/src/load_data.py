import csv

def load_data(filename):
    rows=[]
    with open(filename, "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            row["year"] = int(row["year"])
            row["members"] = int(row["members"])
            row["hired_staff"] = int(row["hired_staff"])
            rows.append(row)
    return rows

