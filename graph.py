import matplotlib.pyplot as plt

from database import fetch_records


def show_graph(name):

    data = fetch_records(name)

    if len(data) == 0:
        print("No Record Found")
        return

    bmi = [i[0] for i in data]

    dates = [i[1] for i in data]

    plt.figure(figsize=(8,4))

    plt.plot(dates, bmi, marker="o")

    plt.title(f"{name}'s BMI Trend")

    plt.xlabel("Date")

    plt.ylabel("BMI")

    plt.xticks(rotation=30)

    plt.tight_layout()

    plt.show()