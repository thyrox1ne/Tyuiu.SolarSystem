from bodies import Body

PLANETS_DATA: dict[str, dict] = {
    "Mercury": {"rp": 0.3075, "e": 0.2056, "omega_deg": -25.6, "color": "#7F8C8D", "rmax": 0.65},
    "Venus":   {"rp": 0.7184, "e": 0.0068, "omega_deg": 0.0,   "color": "#E67E22", "rmax": 1.05},
    "Earth":   {"rp": 0.9833, "e": 0.0167, "omega_deg": 0.0,   "color": "#2980B9", "rmax": 1.45},
    "Mars":    {"rp": 1.3810, "e": 0.0934, "omega_deg": 126.4, "color": "#E74C3C", "rmax": 2.10},
    "Jupiter": {"rp": 4.9504, "e": 0.0488, "omega_deg": -88.3, "color": "#D49A6A", "rmax": 6.50},
    "Saturn":  {"rp": 9.0480, "e": 0.0557, "omega_deg": -10.5, "color": "#E0C068", "rmax": 12.0},
    "Uranus":  {"rp": 18.375, "e": 0.0444, "omega_deg": 68.0,  "color": "#48C9B0", "rmax": 23.0},
    "Neptune": {"rp": 29.766, "e": 0.0112, "omega_deg": -58.0, "color": "#3B5BDB", "rmax": 35.0},
}

PLANET_NAMES = list(PLANETS_DATA.keys())


def create_planet(name: str) -> Body:
    if name not in PLANETS_DATA:
        raise ValueError(f"Неизвестная планета: {name}")
    cfg = PLANETS_DATA[name]
    return Body(
        name=name,
        rp=cfg["rp"],
        e=cfg["e"],
        omega_deg=cfg["omega_deg"],
        color=cfg["color"],
        rmax=cfg["rmax"],
    )