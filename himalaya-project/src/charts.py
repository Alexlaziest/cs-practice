import matplotlib.pyplot as plt


def plot_years(year_averages):
    years = sorted(year_averages)
    values = []

    for year in years:
        values.append(year_averages[year])

    fig, ax = plt.subplots()

    ax.plot(years, values)
    ax.set_title("Среднее число участников экспедиций по годам")
    ax.set_xlabel("Год")
    ax.set_ylabel("Число участников")

    fig.savefig("charts/by_year.png", dpi=160, bbox_inches="tight")
    plt.close(fig)

def plot_seasons(season_averages):
    seasons = ["Winter", "Spring", "Summer", "Autumn"]
    values = []

    for season in seasons:
        values.append(season_averages[season])

    fig, ax = plt.subplots()

    ax.bar(seasons, values)
    ax.set_title("Среднее число участников по сезонам")
    ax.set_xlabel("Сезон")
    ax.set_ylabel("Число участников")
    ax.set_ylim(bottom=0)

    fig.savefig("charts/by_season.png", dpi=160, bbox_inches="tight")
    plt.close(fig)

def plot_histogram(rows):
    members = []

    for row in rows:
        members.append(row["members"])

    fig, ax = plt.subplots()

    ax.hist(members, bins=25, edgecolor="black")
    ax.set_title("Распределение размеров экспедиций")
    ax.set_xlabel("Число участников")
    ax.set_ylabel("Количество экспедиций")

    fig.savefig("charts/histogram.png", dpi=160, bbox_inches="tight")
    plt.close(fig)

def plot_scatter(rows):
    members = []
    staff = []

    for row in rows:
        members.append(row["members"])
        staff.append(row["hired_staff"])

    fig, ax = plt.subplots()

    ax.scatter(members, staff, alpha=0.3)
    ax.set_title("Связь числа участников и нанятого персонала")
    ax.set_xlabel("Число участников")
    ax.set_ylabel("Число нанятых сотрудников")

    fig.savefig("charts/scatter.png", dpi=160, bbox_inches="tight")
    plt.close(fig)

