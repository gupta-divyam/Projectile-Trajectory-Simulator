import csv


columns = ("Launch", "Angle (°)", "Speed (m/s)", "Height (m)", "Gravity (m/s²)",
           "Time (s)", "Peak (m)", "Range (m)")


def row(n, shot):
    return (n, shot["angle"], shot["speed"], shot["height"], shot["gravity"],
            shot["time"], shot["peak"], shot["range"])


def save(path, shots):
    with open(path, "w", newline="", encoding="utf-8-sig") as file:
        writer = csv.writer(file)
        writer.writerow(columns)
        for n, shot in enumerate(shots, 1):
            writer.writerow(row(n, shot))
