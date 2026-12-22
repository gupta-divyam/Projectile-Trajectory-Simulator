from math import cos, hypot, isfinite, radians, sin, sqrt
from sys import float_info


def calculate(angle, speed, height, gravity):
    if not all(isfinite(n) for n in (angle, speed, height, gravity)):
        raise ValueError("Enter finite numbers for all four settings.")
    if not 0 <= angle <= 90:
        raise ValueError("Use an angle between 0 and 90 degrees.")
    if not 0 <= speed <= 10000:
        raise ValueError("Use a speed between 0 and 10,000 m/s.")
    if not 0 <= height <= 100000:
        raise ValueError("Use a height between 0 and 100,000 m.")
    if not 0.01 <= gravity <= 1000:
        raise ValueError("Use gravity between 0.01 and 1,000 m/s².")

    rad = radians(angle)
    vx = 0 if angle == 90 else speed * cos(rad)
    vy = speed * sin(rad)
    vy2 = vy * vy
    impact2 = vy2 + 2 * gravity * height
    if impact2 < float_info.min:
        impact = hypot(vy, sqrt(2 * gravity) * sqrt(height))
    else:
        impact = sqrt(impact2)
    time = (vy + impact) / gravity
    if vy2 < float_info.min:
        rise = vy / (2 * gravity) * vy
    else:
        rise = vy2 / (2 * gravity)
    return {
        "angle": angle,
        "speed": speed,
        "height": height,
        "gravity": gravity,
        "vx": vx,
        "vy": vy,
        "time": time,
        "peak": height + rise,
        "range": vx * time,
    }


def position(shot, t):
    if t >= shot["time"]:
        return shot["range"], 0
    x = shot["vx"] * t
    if shot["peak"] < float_info.min:
        y = shot["height"] + t * (shot["vy"] - shot["gravity"] * t / 2)
    else:
        y = shot["height"] + shot["vy"] * t - shot["gravity"] * t * t / 2
    return x, max(0, y)
