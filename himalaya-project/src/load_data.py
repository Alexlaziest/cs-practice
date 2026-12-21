import csv
rows=[]
with open("data/source.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    for row in reader:
        rows.append(row)
print(len(rows))
print(rows[0])
