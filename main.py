import tkinter as tk
from time import monotonic
from tkinter import filedialog, messagebox, ttk

import controls
import exporter
from physics import calculate
from simulation import colors, draw


def main():
    root = tk.Tk()
    root.title("Physics Projectile Motion Simulator")
    root.geometry("1100x690")
    root.minsize(970, 610)
    root.columnconfigure(1, weight=1)
    root.rowconfigure(0, weight=1)

    shots = [calculate(45, 30, 0, 9.81)]
    elapsed = 0
    duration = 0
    last = 0
    speed = 1
    timer = None

    def show(event=None):
        draw(canvas, shots, elapsed)
        clock.config(text=f"{elapsed:.2f} / {duration:.2f} s")

    def stop():
        nonlocal timer
        if timer is not None:
            root.after_cancel(timer)
            timer = None
        pause.config(text="Resume", state="disabled" if elapsed >= duration else "normal")

    def advance():
        nonlocal elapsed, last
        now = monotonic()
        elapsed = min(duration, elapsed + (now - last) * speed)
        last = now
        show()

    def change_speed(event):
        nonlocal speed
        if timer is not None:
            advance()
        speed = float(rate.get()[:-1])

    def tick():
        nonlocal timer
        advance()
        if elapsed >= duration:
            stop()
        else:
            timer = root.after(20, tick)

    def play():
        nonlocal last
        last = monotonic()
        pause.config(text="Pause", state="normal")
        tick()

    def toggle():
        if timer is None:
            play()
        else:
            advance()
            stop()

    def replay():
        nonlocal elapsed
        stop()
        elapsed = 0
        play()

    def update(start=False):
        nonlocal elapsed, duration
        duration = max((shot["time"] for shot in shots), default=0)
        table.delete(*table.get_children())
        for n, shot in enumerate(shots, 1):
            values = [f"{v:.6g}" for v in exporter.row(n, shot)]
            tag = str(n)
            table.tag_configure(tag, foreground=colors[n - 1])
            table.insert("", "end", values=values, tags=(tag,))
        state = "normal" if shots else "disabled"
        for button in (restart, clear, export):
            button.config(state=state)
        remove.config(state="disabled")
        add_button.config(state="disabled" if len(shots) == len(colors) else "normal")
        if start:
            replay()
        else:
            elapsed = duration
            stop()
            show()

    def add():
        try:
            shot = calculate(*controls.read(fields))
        except ValueError as error:
            messagebox.showerror("Check launch settings", str(error))
            return
        shots.append(shot)
        update(start=True)

    def delete():
        for item in table.selection():
            shots.pop(table.index(item))
        update()

    def reset():
        shots.clear()
        update()

    def save():
        path = filedialog.asksaveasfilename(
            defaultextension=".csv", filetypes=[("CSV files", "*.csv")],
            initialfile="launches.csv"
        )
        if path:
            try:
                exporter.save(path, shots)
            except OSError as error:
                messagebox.showerror("Could not save CSV", str(error))

    title = ("Helvetica", 16, "bold")
    panel = ttk.Frame(root, padding=18)
    panel.grid(row=0, column=0, sticky="ns")
    ttk.Label(panel, text="Launch settings", font=title).pack(anchor="w")
    fields = controls.form(panel)
    add_button = ttk.Button(panel, text="Add launch", command=add)
    add_button.pack(fill="x", pady=(14, 4))
    ttk.Label(panel, text="Compare up to 6 launches").pack()
    ttk.Separator(panel).pack(fill="x", pady=16)
    ttk.Label(panel, text="Playback speed").pack(anchor="w")
    rate = ttk.Combobox(panel, values=("0.25x", "0.5x", "1x", "2x", "5x", "10x", "100x"),
                        state="readonly", width=12)
    rate.set("1x")
    rate.bind("<<ComboboxSelected>>", change_speed)
    rate.pack(fill="x", pady=(4, 10))
    pause = ttk.Button(panel, command=toggle)
    pause.pack(fill="x")
    restart = ttk.Button(panel, text="Replay all", command=replay)
    restart.pack(fill="x", pady=4)

    view = ttk.Frame(root, padding=(0, 16, 16, 16))
    view.grid(row=0, column=1, sticky="nsew")
    view.columnconfigure(0, weight=1)
    view.rowconfigure(1, weight=1)
    ttk.Label(view, text="Projectile trajectories", font=title).grid(row=0, sticky="w")
    clock = ttk.Label(view)
    clock.grid(row=0, column=0, sticky="e")
    canvas = tk.Canvas(view, background="white", highlightthickness=0, height=280)
    canvas.grid(row=1, sticky="nsew", pady=12)
    canvas.bind("<Configure>", show)

    bar = ttk.Frame(view)
    bar.grid(row=2, sticky="ew", pady=(0, 6))
    ttk.Label(bar, text="Flight statistics", font=title).pack(side="left")
    export = ttk.Button(bar, text="Export CSV", command=save)
    export.pack(side="right")
    clear = ttk.Button(bar, text="Clear all", command=reset)
    clear.pack(side="right", padx=5)
    remove = ttk.Button(bar, text="Remove selected", command=delete)
    remove.pack(side="right")

    table = ttk.Treeview(view, columns=exporter.columns, show="headings",
                         height=6, selectmode="browse")
    table.grid(row=3, sticky="ew")
    for name in exporter.columns:
        table.heading(name, text=name)
        table.column(name, anchor="center", width=90)
    table.bind("<<TreeviewSelect>>", lambda event: remove.config(
        state="normal" if table.selection() else "disabled"))
    update()
    root.mainloop()


if __name__ == "__main__":
    main()
