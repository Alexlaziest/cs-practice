import numpy as np
from load_data import load_data

rows = load_data("data/source.csv")

members = []
pairs = []

for row in rows:
    members.append(row["members"])
    pairs.append([row["members"], row["hired_staff"]])

values = np.array(members)

print("Форма массива:", values.shape)
print("Среднее:", values.mean())
print("Максимум:", values.max())

above_average = values[values > values.mean()]

print("Количество значений выше среднего:", len(above_average))

table = np.array(pairs)

print("Форма таблицы:", table.shape)
print("Первые три строки:")
print(table[:3, :2])