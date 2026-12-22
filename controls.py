from tkinter import ttk


def form(panel):
    fields = {}
    settings = [
        ("Angle (°)", "45"),
        ("Initial speed (m/s)", "30"),
        ("Launch height (m)", "0"),
        ("Gravity (m/s²)", "9.81"),
    ]
    for label, value in settings:
        ttk.Label(panel, text=label).pack(anchor="w", pady=(12, 3))
        entry = ttk.Entry(panel, width=20)
        entry.insert(0, value)
        entry.pack(fill="x")
        fields[label] = entry
    return fields


def read(fields):
    values = []
    for label, entry in fields.items():
        try:
            values.append(float(entry.get()))
        except ValueError:
            entry.focus_set()
            raise ValueError(f"Enter a number for {label}.") from None
    return values
