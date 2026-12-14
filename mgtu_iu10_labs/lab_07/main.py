class Graph:
    def __init__(self, n):
        self.edges = {v: {} for v in range(1, n + 1)}

    def add_edge(self, a, b, weight):
        self.edges[a][b] = weight

    def deykstra(self, start, end):
        distance = dict.fromkeys(self.edges, 99999999999)
        distance[start] = 0
        parent = {}
        visited = set()

        while True:
            best = 99999999999999999
            current = None
            for i in self.edges:
                if i not in visited and distance[i] < best:
                    best = distance[i]
                    current = i

            if current is None:
                return [], 999999999999999999
            if current == end:
                break

            visited.add(current)
            for neighbor, weight in self.edges[current].items():
                new_distance = best + weight
                if new_distance < distance[neighbor]:
                    distance[neighbor] = new_distance
                    parent[neighbor] = current

        path = [end]
        while path[-1] != start:
            path.append(parent[path[-1]])
        path.reverse()
        return path, distance[end]


def print_graph(g):
    """Выводит все рёбра графа."""
    for v in g.edges:
        for nb, w in g.edges[v].items():
            print(f"  {v} -> {nb} (вес {w})")


def main():
    # Создаём графы
    g4 = Graph(7)
    for u, v, w in [(1,2,9),(1,3,2),(2,4,4),(2,5,12),(3,2,6),
                    (3,5,28),(3,6,10),(4,5,16),(4,7,19),
                    (5,7,3),(6,5,15),(6,7,25)]:
        g4.add_edge(u, v, w)

    g5 = Graph(8)
    def add_undirected(g, a, b, w):
        g.add_edge(a, b, w)
        g.add_edge(b, a, w)
    for u, v, w in [(1,5,3),(1,6,4),(2,5,1),(2,3,3),(2,7,15),
                    (3,6,10),(3,7,6),(3,8,1),(4,7,1),
                    (4,8,2),(5,6,9),(6,7,7)]:
        add_undirected(g5, u, v, w)

    # Задание 4 и 5 — сразу выводим ответы
    print("=== Задание 4: граф 004, путь 1 -> 7 ===")
    path, length = g4.deykstra(1, 7)
    print("Путь:", *path, sep=" ")
    print("Длина:", length)

    print("\n=== Задание 5: граф 014, путь 3 -> 8 ===")
    path, length = g5.deykstra(3, 8)
    print("Путь:", *path, sep=" ")
    print("Длина:", length)

    # Задание 2: диалоговое меню
    print("\n=== Задание 2: Диалоговый режим ===")
    current = g5
    name = "014"

    while True:
        print(f"\n--- Меню (граф {name}) ---")
        print("1. Показать граф")
        print("2. Найти путь (Дейкстра)")
        print("3. Сменить граф (004/014)")
        print("4. Добавить ребро")
        print("0. Выход")

        choice = input("Выбор: ").strip()

        if choice == "1":
            print_graph(current)

        elif choice == "2":
            try:
                s = int(input("От: "))
                e = int(input("До: "))
                path, length = current.deykstra(s, e)
                if path:
                    print("Путь:", *path, sep=" ")
                    print("Длина:", length)
                else:
                    print("Пути нет")
            except ValueError:
                print("Введите числа!")

        elif choice == "3":
            if name == "014":
                current = g4
                name = "004"
            else:
                current = g5
                name = "014"
            print(f"Выбран граф {name}")

        elif choice == "4":
            try:
                u = int(input("u: "))
                v = int(input("v: "))
                w = int(input("вес: "))
                current.add_edge(u, v, w)
                if name == "014":  # неориентированный — добавляем обратно
                    current.add_edge(v, u, w)
                print("Ребро добавлено")
            except ValueError:
                print("Введите числа!")

        elif choice == "0":
            print("Выход")
            break

        else:
            print("Неверный пункт")


if __name__ == "__main__":
    main()
