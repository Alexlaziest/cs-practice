from load_data import load_data

def average_members(rows):
    mem = 0
    for row in rows:
        mem+=row["members"]
    return mem/len(rows)

def average_membersandstaff(rows):
    mem=0
    staff=0
    for row in rows:
        mem+=row["members"]
        staff+=row["hired_staff"]
    return (mem+staff)/len(rows)

rows = load_data("data/source.csv")
