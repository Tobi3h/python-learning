COLORS_MAP= [
    "black",
    "brown",
    "red",
    "orange",
    "yellow",
    "green",
    "blue",
    "violet",
    "grey",
    "white",
]

SI_PREFIXES = {
    "ohms": 1,
    "kiloohms": 1e3,
    "megaohms": 1e6,
    "gigaohms": 1e9,
    "teraohms": 1e12,
    "petaohms": 1e15,
    "exaohms": 1e18,
    "zettaohms": 1e21,
    "yottaohms": 1e24,
}

TOLERANCE_MAP = {
    "grey": 0.05,
    "violet": 0.1,
    "blue": 0.25,
    "green": 0.5,
    "brown": 1,
    "red": 2,
    "gold": 5,
    "silver": 10
}
def resistor_label(colors):
    if len(colors) == 1:
        return "0 ohms"
    multiplier = COLORS_MAP.index(colors[-2])
    tolerance = TOLERANCE_MAP[colors[-1]]
    digits = colors[:-2]
    value = 0
    
    for color in digits:
        value = value * 10 + COLORS_MAP.index(color)
        
    value *= 10 ** multiplier
    
    units = list(SI_PREFIXES.items())

    unit_name = "ohms"
    for name, factor in units:
        if value >= factor:
            unit_name = name

    value = value / SI_PREFIXES[unit_name]

    return f"{value:g} {unit_name} ±{tolerance}%"