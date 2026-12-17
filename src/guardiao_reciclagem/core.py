"""Core risk engine for ARA 1058 Recycling Guardian (stdlib only)."""
from __future__ import annotations

MATERIALS = ("plastic", "glass", "metal", "paper", "organic", "electronics", "textile", "mixed")
# Material sensitivity multipliers: organics/electronics degrade or leak faster.
SENSITIVITY = {"plastic": 1.0, "glass": 1.1, "metal": 0.9, "paper": 1.15,
               "organic": 1.3, "electronics": 1.25, "textile": 1.05, "mixed": 1.2}

DEMO_BATCHES = [
    {"name": "PET bales A1", "material": "plastic", "kg": 420, "contamination_pct": 8,
     "moisture_pct": 5, "sharps": False, "hazardous": False, "storage_days": 6, "temperature_c": 24},
    {"name": "Glass cullet G2", "material": "glass", "kg": 610, "contamination_pct": 14,
     "moisture_pct": 3, "sharps": True, "hazardous": False, "storage_days": 12, "temperature_c": 26},
    {"name": "Cardboard P3", "material": "paper", "kg": 280, "contamination_pct": 18,
     "moisture_pct": 32, "sharps": False, "hazardous": False, "storage_days": 21, "temperature_c": 29},
    {"name": "Food organics O4", "material": "organic", "kg": 350, "contamination_pct": 22,
     "moisture_pct": 55, "sharps": False, "hazardous": False, "storage_days": 9, "temperature_c": 33},
    {"name": "E-waste E5", "material": "electronics", "kg": 140, "contamination_pct": 10,
     "moisture_pct": 4, "sharps": True, "hazardous": True, "storage_days": 34, "temperature_c": 27},
    {"name": "Scrap metal M6", "material": "metal", "kg": 900, "contamination_pct": 5,
     "moisture_pct": 6, "sharps": True, "hazardous": False, "storage_days": 18, "temperature_c": 25},
]


def _num(b, key, lo, hi):
    v = b.get(key)
    if isinstance(v, bool) or not isinstance(v, (int, float)):
        raise ValueError(f"{key} must be a number")
    if not lo <= v <= hi:
        raise ValueError(f"{key} must be between {lo} and {hi}")
    return float(v)


def score_batch(b):
    """Risk 0..100. Weights: contamination 35, moisture 20, sharps 12,
    hazardous 18, storage 8 (saturates at 30 days), heat 7 (above 28C,
    saturates at 42C). Material sensitivity scales the sum, capped at 100."""
    if not isinstance(b, dict):
        raise ValueError("batch must be an object")
    name = str(b.get("name", "")).strip()
    material = str(b.get("material", "")).strip().lower()
    if not name:
        raise ValueError("name is required")
    if material not in MATERIALS:
        raise ValueError(f"material must be one of {', '.join(MATERIALS)}")
    kg = _num(b, "kg", 0.01, 1_000_000)
    cont = _num(b, "contamination_pct", 0, 100)
    moist = _num(b, "moisture_pct", 0, 100)
    days = _num(b, "storage_days", 0, 3650)
    temp = _num(b, "temperature_c", -30, 80)
    sharps, hazardous = bool(b.get("sharps")), bool(b.get("hazardous"))
    parts = {
        "contamination": round(cont / 100 * 35, 2),
        "moisture": round(moist / 100 * 20, 2),
        "sharps": 12.0 if sharps else 0.0,
        "hazardous": 18.0 if hazardous else 0.0,
        "storage": round(min(days, 30) / 30 * 8, 2),
        "heat": round(max(0.0, min(temp, 42) - 28) / 14 * 7, 2),
    }
    score = round(min(100.0, sum(parts.values()) * SENSITIVITY[material]), 1)
    level = "low" if score < 30 else "moderate" if score < 55 else "high" if score < 75 else "critical"
    actions = []
    if hazardous:
        actions.append("specialized_channel")
    if sharps:
        actions.append("isolate_sharps")
    if cont >= 15:
        actions.append("resort")
    elif cont >= 8:
        actions.append("inspect_contamination")
    if moist >= 25:
        actions.append("dry_before_baling")
    if days >= 21:
        actions.append("expedite_dispatch")
    if temp >= 32:
        actions.append("ventilate_shade")
    if not actions:
        actions.append("release")
    return {"name": name, "material": material, "kg": kg, "contamination_pct": cont,
            "moisture_pct": moist, "sharps": sharps, "hazardous": hazardous,
            "storage_days": days, "temperature_c": temp, "score": score,
            "level": level, "breakdown": parts, "actions": actions}


def analyze(batches):
    if not isinstance(batches, list) or not batches:
        raise ValueError("batches must be a non-empty list")
    scored = sorted((score_batch(b) for b in batches), key=lambda x: -x["score"])
    total_kg = round(sum(x["kg"] for x in scored), 1)
    weighted = round(sum(x["score"] * x["kg"] for x in scored) / total_kg, 1)
    by_level = {k: sum(1 for x in scored if x["level"] == k)
                for k in ("low", "moderate", "high", "critical")}
    by_material = {}
    for x in scored:
        m = by_material.setdefault(x["material"], {"batches": 0, "kg": 0.0, "max_score": 0.0})
        m["batches"] += 1; m["kg"] = round(m["kg"] + x["kg"], 1)
        m["max_score"] = max(m["max_score"], x["score"])
    queue = [{"name": x["name"], "score": x["score"], "actions": x["actions"]}
             for x in scored if x["actions"] != ["release"]]
    return {"batches": scored, "total_kg": total_kg, "weighted_risk": weighted,
            "by_level": by_level, "by_material": by_material,
            "worst": scored[0]["name"], "corrective_queue": queue}


def demo():
    return {"agent": "ara1058", "reference_date": "2026-12-17", **analyze(DEMO_BATCHES)}


def grafico_svg(result=None):
    r = result or demo()
    rows = r["batches"]
    h = 90 + len(rows) * 44
    colors = {"low": "#3ddc97", "moderate": "#ffd166", "high": "#ff8a3d", "critical": "#ff4d6d"}
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="880" height="{h}" viewBox="0 0 880 {h}">',
           '<rect width="880" height="100%" fill="#101014"/>',
           '<rect x="0" y="0" width="880" height="6" fill="#ff8a3d"/>',
           '<text x="36" y="42" fill="#f5f2ec" font-family="sans-serif" font-size="24" font-weight="bold">ARA 1058 — Recycling risk by batch</text>',
           f'<text x="36" y="66" fill="#a8a29e" font-family="sans-serif" font-size="14">weighted risk {r["weighted_risk"]} · {r["total_kg"]} kg · worst: {r["worst"]}</text>']
    for i, b in enumerate(rows):
        y = 92 + i * 44
        w = round(b["score"] * 4.6, 1)
        out += [f'<text x="36" y="{y+17}" fill="#f5f2ec" font-family="sans-serif" font-size="14">{b["name"]}</text>',
                f'<rect x="250" y="{y}" width="460" height="22" rx="11" fill="#26262e"/>',
                f'<rect x="250" y="{y}" width="{w}" height="22" rx="11" fill="{colors[b["level"]]}"/>',
                f'<text x="724" y="{y+17}" fill="{colors[b["level"]]}" font-family="sans-serif" font-size="15" font-weight="bold">{b["score"]} {b["level"]}</text>']
    out.append("</svg>")
    return "\n".join(out) + "\n"
