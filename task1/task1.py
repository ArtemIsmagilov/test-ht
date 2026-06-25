def get_path(n, m):
    path = []
    current = 1
    visited = set()
    while current not in visited:
        visited.add(current)
        path.append(str(current))
        current = ((current - 1 + m - 1) % n) + 1
    return "".join(path)


def main():
    n1, m1 = map(int, input().split())
    n2, m2 = map(int, input().split())
    if n1 <= 0 or m1 <= 0 or n2 <= 0 or m2 <= 0:
        print("Ошибка: все параметры должны быть положительными числами")
        exit(1)
    path1 = get_path(n1, m1)
    path2 = get_path(n2, m2)
    print(path1 + path2)


if __name__ == "__main__":
    main()
