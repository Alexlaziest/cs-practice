from load_data import load_data
from charts import plot_years, plot_seasons, plot_histogram, plot_scatter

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

season_averages = average_group(rows, "season")
year_averages = average_group(rows, "year")

best = best_season(season_averages)
spring = season_averages["Spring"]
autumn = season_averages["Autumn"]

lines = [
    f"Количество экспедиций: {len(rows)}",
    f"Среднее число участников: {average_members(rows):.2f}",
    f"Средний размер экспедиции: {average_membersandstaff(rows):.2f}",
    f"Лидирующий сезон: {best}",
    f"Среднее число участников в нём: {season_averages[best]:.2f}",
    f"Весна: {spring:.2f}",
    f"Осень: {autumn:.2f}",
    f"Разница (весна минус осень): {spring - autumn:.2f}",
    "",
    "Среднее число участников по годам:"
]

for year in sorted(year_averages):
    lines.append(f"{year}: {year_averages[year]:.2f}")

with open("results/answers.txt", "w", encoding="utf-8") as file:
    for line in lines:
        print(line)
        file.write(line + "\n")

plot_years(year_averages)
plot_seasons(season_averages)
plot_histogram(rows)
plot_scatter(rows)