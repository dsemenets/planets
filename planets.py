PLANETS = [
    {"name": "Mercury", "index": -1, "distance": 57.9, "diameter": 4879},
    {"name": "Venus", "index": 0, "distance": 108.2, "diameter": 12104},
    {"name": "Earth", "index": 1, "distance": 149.6, "diameter": 12742},
    {"name": "Mars", "index": 2, "distance": 227.9, "diameter": 6779},
    {"name": "Asteroids", "index": 3, "distance": 413.9, "diameter": 0},
    {"name": "Jupiter", "index": 4, "distance": 778.5, "diameter": 139822},
    {"name": "Saturn", "index": 5, "distance": 1433.5, "diameter": 116464},
    {"name": "Uranus", "index": 6, "distance": 2872.5, "diameter": 50724},
    {"name": "Neptune", "index": -2, "distance": 4495.1, "diameter": 49244},
    {"name": "Pluto", "index": 7, "distance": 5909.2, "diameter": 2376.6},
    {"name": "Erida", "index": 8, "distance": 10127.92, "diameter": 1163},
]

def calc_distance(index: int) -> float:
    if index == -1:
        d = 0.0
    elif index >= 0:
        d = 3.0 * (1<<index)
    else:
        return 0.0
    return (d+4.0)/10.0

def do_main():
    for i in range(0, 11):
        print(f"{PLANETS[i]['name']}: {calc_distance(PLANETS[i]['index'])} "
              f"{PLANETS[i]['distance']/PLANETS[2]['distance']:.2f}")

if __name__ == "__main__":
    do_main()