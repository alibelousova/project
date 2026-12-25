import csv


def load_data(path):
    rows = []
    with open(path, encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            row["track_popularity"] = float(row["track_popularity"])
            row["duration_ms"] = float(row["duration_ms"])
            row["danceability"] = float(row["danceability"])
            row["energy"] = float(row["energy"])
            row["year"] = int(row["track_album_release_date"][:4])
            rows.append(row)
    return rows
