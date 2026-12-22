# Projectile Trajectory Simulator

A Python desktop simulator for exploring projectile motion and comparing different launch conditions.

## Features
- Change launch angle, initial speed, height and gravity.
- Compare up to six trajectories.
- Animate, pause and replay launches at different speeds.
- Calculate flight time, maximum height and horizontal range.
- Export launch statistics as CSV.

## Run
With Python 3 and Tkinter installed:
```bash
python3 main.py
```

## Files
- main.py: desktop interface
- physics.py: motion calculations
- simulation.py: trajectory drawing
- controls.py: launch settings
- exporter.py: CSV export

The model assumes constant gravity and ignores air resistance.