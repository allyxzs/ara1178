"""Core: support needs x people who can help -> coverage thermometer."""
AREAS = ["emotional", "practical", "work", "health", "social"]

def demo_data():
    return {
        "needs": [
            {"area": "emotional", "urgency": 8}, {"area": "practical", "urgency": 6},
            {"area": "work", "urgency": 7}, {"area": "health", "urgency": 9},
            {"area": "social", "urgency": 5}],
        "supports": [
            {"name": "Ana", "availability": 8, "areas": ["emotional", "social"]},
            {"name": "Bruno", "availability": 6, "areas": ["practical", "work"]},
            {"name": "Carla", "availability": 7, "areas": ["emotional", "health"]},
            {"name": "Diego", "availability": 4, "areas": ["work", "social"]}],
    }

def level(score):
    return "strong" if score >= 75 else "partial" if score >= 45 else "fragile"

def analyze(data):
    if not isinstance(data, dict):
        raise ValueError("expected an object with needs and supports")
    needs, supports = data.get("needs"), data.get("supports")
    if not needs or not isinstance(needs, list):
        raise ValueError("needs must be a non-empty list")
    if not supports or not isinstance(supports, list):
        raise ValueError("supports must be a non-empty list")
    for s in supports:
        if not str(s.get("name", "")).strip():
            raise ValueError("support without name")
        if not 0 <= float(s.get("availability", -1)) <= 10:
            raise ValueError("availability must be 0-10")
        for a in s.get("areas", []):
            if a not in AREAS:
                raise ValueError(f"unknown area {a}")
    items, weighted, total_urgency, covered, gaps, single = [], 0.0, 0.0, 0, 0, 0
    for nd in needs:
        area, urgency = nd.get("area"), float(nd.get("urgency", 0))
        if area not in AREAS:
            raise ValueError(f"unknown area {area}")
        if not 1 <= urgency <= 10:
            raise ValueError("urgency must be 1-10")
        people = [s for s in supports if area in s.get("areas", [])]
        best = max(people, key=lambda s: float(s["availability"]), default=None)
        cov = float(best["availability"]) * 10 if best else 0.0
        is_covered = cov >= 60
        covered += 1 if is_covered else 0
        gaps += 0 if is_covered else 1
        single += 1 if len(people) == 1 else 0
        weighted += cov * urgency
        total_urgency += urgency
        items.append({
            "name": area, "tag": "covered" if is_covered else "gap",
            "value": round(cov),
            "detail": (f"{best['name']} · {len(people)} people" if best else "nobody yet"),
            "area": area, "urgency": urgency, "people": len(people),
            "best": best["name"] if best else None})
    score = round(weighted / total_urgency) if total_urgency else 0
    items.sort(key=lambda i: (-i["urgency"], i["area"]))
    tips = []
    if gaps:
        tips.append("fill_gap")
    if single:
        tips.append("confirm_backup")
    tips += ["thank_network", "review_plan"]
    return {
        "count": len(needs), "score": score, "level": level(score),
        "kpis": [{"key": "k_count", "value": str(len(needs))},
                 {"key": "k_covered", "value": f"{covered}/{len(needs)}"},
                 {"key": "k_gaps", "value": str(gaps)}],
        "items": items, "tips": tips,
        "covered": covered, "gaps": gaps, "single_person_areas": single,
        "supports": len(supports)}

def chart_svg(data=None):
    s = analyze(data or demo_data())
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 480" role="img" aria-label="Support coverage by area">',
           '<rect width="880" height="480" fill="#12240a"/>'
           '<text x="40" y="46" font-family="monospace" font-size="24" font-weight="700" fill="#f2ffe0">'
           'ARA 1178 — Support coverage by area (%)</text>']
    for i, it in enumerate(s["items"]):
        y, w = 86 + i * 72, it["value"] / 100 * 430
        color = "#a3e635" if it["tag"] == "covered" else "#facc15"
        out.append(f'<text x="40" y="{y + 24}" font-family="monospace" font-size="17" fill="#e2f5c4">{it["area"]}</text>')
        out.append(f'<rect x="220" y="{y}" width="{w:.1f}" height="36" rx="10" fill="{color}"/>')
        out.append(f'<text x="{232 + w:.1f}" y="{y + 24}" font-family="monospace" font-size="16" '
                   f'font-weight="700" fill="#ffffff">{it["value"]}% {it["detail"]}</text>')
    out.append("</svg>")
    return "\n".join(out) + "\n"
