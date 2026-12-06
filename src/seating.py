"""Simple seating planner: group guests by family, fill tables of N seats.

Keeps families together where possible; leftover seats are filled with
other guests. Pure, deterministic, no AI key needed.
"""

def plan_seating(guests, table_size=8):
    """guests: list of dicts with 'name' and 'family'. Returns list of tables."""
    families: dict[str, list] = {}
    for g in guests:
        families.setdefault(g.get("family", "Friends"), []).append(g["name"])
    tables, current = [], []
    for family, names in families.items():
        for name in names:
            if len(current) >= table_size:
                tables.append(current); current = []
            current.append(name)
    if current:
        tables.append(current)
    return [{"table": i + 1, "seats": t, "seats_used": len(t), "seats_free": table_size - len(t)}
            for i, t in enumerate(tables)]
