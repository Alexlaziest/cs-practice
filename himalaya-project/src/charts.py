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