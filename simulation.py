from physics import position


colors = ("#1764b5", "#bc4a12", "#08765b", "#8344ad", "#b02c60", "#79630b")
ink = "#34465a"
grid = "#dce4ed"


def draw(canvas, shots, elapsed):
    canvas.delete("all")
    left = 82
    bottom = canvas.winfo_height() - 47
    width = canvas.winfo_width() - left - 45
    height = bottom - 36
    if width <= 0 or height <= 0:
        return

    distance = max((shot["range"] for shot in shots), default=0) or 1
    peak = max((shot["peak"] for shot in shots), default=0) or 1
    canvas.create_text(left, 15, text="Height (m)", fill=ink, anchor="w")
    canvas.create_text(left + width / 2, bottom + 34, text="Distance (m)", fill=ink)
    for i in range(6):
        x = left + width * i / 5
        y = bottom - height * i / 5
        canvas.create_line(x, 36, x, bottom, fill=grid if i else ink)
        canvas.create_line(left, y, left + width, y, fill=grid if i else ink)
        canvas.create_text(x, bottom + 14, text=f"{distance * i / 5:.4g}", fill=ink)
        canvas.create_text(left - 8, y, text=f"{peak * i / 5:.4g}", anchor="e", fill=ink)

    for n, shot in enumerate(shots):
        color = colors[n]
        end = min(elapsed, shot["time"])
        points = []
        for i in range(121):
            x, y = position(shot, end * (i / 120))
            px = left + width * x / distance
            py = bottom - height * y / peak
            points.extend((px, py))
        canvas.create_line(points, width=2, fill=color)
        canvas.create_oval(px - 5, py - 5, px + 5, py + 5, fill=color, outline="white")
