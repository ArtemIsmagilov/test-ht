def read_ellipse_data():
    with open("circle.txt") as file:
        lines = file.readlines()
        center_x, center_y = map(float, lines[0].strip().split())
        radius_x, radius_y = map(float, lines[1].strip().split())
    return center_x, center_y, radius_x, radius_y


def read_points():
    points = []
    with open("dot.txt") as file:
        for line in file:
            if line.strip():
                x, y = map(float, line.strip().split())
                points.append((x, y))
    return points


def check_point_position(x, y, cx, cy, rx, ry):
    if rx <= 0 or ry <= 0:
        raise ValueError("Радиусы должны быть положительными")
    value = ((x - cx) ** 2) / (rx**2) + ((y - cy) ** 2) / (ry**2)
    epsilon = 1e-10

    if value < 1 - epsilon:
        return 1
    elif abs(value - 1) <= epsilon:
        return 0
    else:
        return 2


def main():
    cx, cy, rx, ry = read_ellipse_data()
    points = read_points()
    results = []
    for x, y in points:
        pos = check_point_position(x, y, cx, cy, rx, ry)
        results.append(str(pos))
    print("\n".join(results))


if __name__ == "__main__":
    main()
