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
def value(colors):
    return 10 * COLORS_MAP.index(colors[0]) + COLORS_MAP.index(colors[1])
