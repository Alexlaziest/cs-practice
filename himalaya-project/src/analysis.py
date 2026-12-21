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

def average_group(rows, column):
    groups = {}

    for row in rows:
        key = row[column]

        if key not in groups:
            groups[key] = []

        groups[key].append(row)

    res = {}

    for key in groups:
        res[key] = average_members(groups[key])

    return res

def best_season(averages):
    best_season = ""
    max_average = -1

    for season in averages:
        if season != "Unknown" and averages[season] > max_average:
            max_average = averages[season]
            best_season = season

    return best_season


rows = load_data("data/source.csv")

print("Количество экспедиций:", len(rows))
print("Среднее число участников:", round(average_members(rows), 2))
print("Средний размер экспедиции:", round(average_membersandstaff(rows), 2))

season_averages = average_group(rows, "season")
best = best_season(season_averages)

print("Лидирующий сезон:", best)
print("Среднее число участников в нём:", round(season_averages[best], 2))

year_averages = average_group(rows, "year")

for year in sorted(year_averages):
    print(year, round(year_averages[year], 2))

spring = season_averages["Spring"]
autumn = season_averages["Autumn"]

print("Весна:", round(spring, 2))
print("Осень:", round(autumn, 2))
print("Разница (весна минус осень):", round(spring - autumn, 2))