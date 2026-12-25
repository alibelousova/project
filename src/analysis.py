import matplotlib.pyplot as plt
import numpy as np

from load_data import load_data


def total(rows, column):
    """Сумма одного столбца."""
    result = 0
    for row in rows:
        result += row[column]
    return result


def average(numbers):
    """Среднее значение списка."""
    return sum(numbers) / len(numbers)


def average_by(rows, group_column, value_column):
    """Среднее значение столбца для каждой группы (жанра или года)."""
    groups = {}
    for row in rows:
        name = row[group_column]
        if name not in groups:
            groups[name] = []
        groups[name].append(row[value_column])

    result = {}
    for name in groups:
        result[name] = average(groups[name])
    return result


def popularity_per_minute(rows):
    """Новое число: баллы популярности на одну минуту песни."""
    result = []
    for row in rows:
        minutes = row["duration_ms"] / 60000
        result.append(row["track_popularity"] / minutes)
    return result


def make_report(rows):
    genres = average_by(rows, "playlist_genre", "track_popularity")
    years = average_by(rows, "year", "track_popularity")
    top_genre = max(genres, key=genres.get)

    lines = [
        f"Строк в файле: {len(rows)}",
        f"Средняя популярность: {total(rows, 'track_popularity') / len(rows):.1f} из 100",
        f"Самый популярный жанр: {top_genre} ({genres[top_genre]:.1f})",
        f"Средняя популярность pop: {genres['pop']:.1f}",
        f"Средняя популярность rock: {genres['rock']:.1f}",
        f"Средняя популярность на минуту песни: {average(popularity_per_minute(rows)):.1f}",
        "Средняя популярность по годам выхода:",
    ]
    for year in sorted(years):
        lines.append(f"  {year}: {years[year]:.1f}")
    return "\n".join(lines)


def numpy_block(rows):
    values = np.array([row["track_popularity"] for row in rows])
    print("Форма массива:", values.shape)
    print("Среднее и максимум:", values.mean(), values.max())

    above_average = values[values > values.mean()]  # маска: песни популярнее среднего
    print("Песен популярнее среднего:", len(above_average))

    table = np.array([[row["duration_ms"], row["track_popularity"]] for row in rows])
    print("Форма таблицы:", table.shape)
    print("Первые 3 строки и 2 столбца:")
    print(table[:3, :2])


def save_chart(fig, ax, title, xlabel, ylabel, filename):
    """Подписывает график и сохраняет его."""
    ax.set_title(title)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    fig.savefig("charts/" + filename, dpi=160, bbox_inches="tight")
    plt.close(fig)


def draw_charts(rows):
    years = average_by(rows, "year", "track_popularity")
    genres = average_by(rows, "playlist_genre", "track_popularity")

    fig, ax = plt.subplots()
    names = sorted(years)
    ax.plot(names, [years[y] for y in names])
    save_chart(fig, ax, "Популярность по годам выхода", "Год", "Средняя популярность", "by_year.png")

    fig, ax = plt.subplots()
    ax.bar(list(genres.keys()), list(genres.values()))
    save_chart(fig, ax, "Популярность по жанрам", "Жанр", "Средняя популярность", "by_category.png")

    fig, ax = plt.subplots()
    ax.hist([row["track_popularity"] for row in rows], bins=20)
    save_chart(fig, ax, "Распределение популярности", "Популярность", "Количество песен", "histogram.png")

    fig, ax = plt.subplots()
    ax.scatter([row["danceability"] for row in rows], [row["energy"] for row in rows], s=3, alpha=0.1)
    save_chart(fig, ax, "Танцевальность и энергичность", "Танцевальность", "Энергичность", "scatter.png")


def main():
    rows = load_data("data/source.csv")

    report = make_report(rows)
    print(report)
    with open("results/answers.txt", "w", encoding="utf-8") as file:
        file.write(report + "\n")

    numpy_block(rows)
    draw_charts(rows)


if __name__ == "__main__":
    main()
