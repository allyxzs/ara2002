"""ARA 2002 — Robot Vacuum Route Lab. Local-first, standard library only."""
import math

DEMO = {'area_m2': 85, 'rooms': 5, 'obstacle_pct': 18, 'width_cm': 34, 'speed_ms': 0.3, 'battery_min': 90, 'overlap_pct': 15}


def clamp(v, lo, hi):
    return max(lo, min(hi, v))


def m(key, value, unit):
    return {"key": key, "value": round(value + 1e-9, 2), "unit": unit}


def result(metrics, warnings, verdict):
    return {"metrics": metrics, "warnings": warnings, "verdict": verdict}


def compute(inp):
    if inp["area_m2"] <= 0 or inp["width_cm"] <= 0 or inp["speed_ms"] <= 0:
        raise ValueError("area_m2, width_cm and speed_ms must be positive")
    width = inp["width_cm"] / 100 * (1 - inp["overlap_pct"] / 100)
    free = inp["area_m2"] * (1 - inp["obstacle_pct"] / 100)
    path = free / width
    minutes = path / inp["speed_ms"] / 60 * (1 + inp["rooms"] * 0.03)
    coverage = clamp(100 - inp["obstacle_pct"] * 0.55 - max(0, 12 - inp["overlap_pct"]) * 0.8, 0, 100)
    charges = math.ceil(minutes / inp["battery_min"])
    turns = round(path / 4.2 + inp["rooms"] * 14)
    missed = inp["area_m2"] * (100 - coverage) / 100
    warnings = []
    if inp["obstacle_pct"] >= 25: warnings.append("obstacles")
    if charges > 1: warnings.append("battery")
    if inp["overlap_pct"] < 10: warnings.append("overlap_low")
    verdict = "efficient" if coverage >= 88 and charges <= 1 else "ok" if coverage >= 75 else "slow"
    return result([m("path_m", path, "m"), m("minutes", minutes, "min"), m("coverage_pct", coverage, "%"),
                   m("charges", charges, ""), m("turns", turns, ""), m("missed_m2", missed, "m²")], warnings, verdict)


def chart_svg():
    """Deterministic bar chart of the demo metrics."""
    r = compute(DEMO)
    mx = max([1.0] + [x["value"] for x in r["metrics"]])
    s = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 420"><rect width="760" height="420" fill="#070b14"/>']
    s.append('<text x="36" y="46" font-family="sans-serif" font-size="24" font-weight="bold" fill="#eef4ff">ARA 2002 — Robot Vacuum Route Lab</text>')
    for i, mt in enumerate(r["metrics"]):
        y = 80 + i * 52
        w = max(2.0, mt["value"] / mx * 430)
        s.append(f'<text x="36" y="{y + 20}" font-family="sans-serif" font-size="15" fill="#a9bcd4">{mt["key"]}</text>')
        s.append(f'<rect x="250" y="{y}" width="{w:.2f}" height="26" rx="8" fill="#fbbf24"/>')
        s.append(f'<text x="{262 + w:.2f}" y="{y + 20}" font-family="sans-serif" font-size="15" fill="#eef4ff">{mt["value"]:.2f} {mt["unit"]}</text>')
    s.append("</svg>")
    return "\n".join(s) + "\n"
