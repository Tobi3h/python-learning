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
def label(colors):
    first = COLORS_MAP.index(colors[0])
    second = COLORS_MAP.index(colors[1])
    multiplier = COLORS_MAP.index(colors[2])

    value = (first * 10 + second) * (10 ** multiplier)

    
    units = list(SI_PREFIXES.items())

    unit_name = "ohms"
    for name, factor in units:
        if value >= factor:
            unit_name = name

    value = value / SI_PREFIXES[unit_name]

    return f"{int(value)} {unit_name}"