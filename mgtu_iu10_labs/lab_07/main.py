# =============================================================================
# ЗАДАНИЕ 1: Класс Graph с набором операций
# =============================================================================

class Graph:
    """
    Задание 1: Граф реализован в виде класса.
    Каждая операция — метод класса.
    """

    def __init__(self, directed=False):
        self.directed = directed
        self.adj_list = {}

    def add_vertex(self, v):
        """Добавить вершину."""
        if v not in self.adj_list:
            self.adj_list[v] = []

    def add_edge(self, u, v, weight=1):
        """Добавить ребро."""
        self.add_vertex(u)
        self.add_vertex(v)
        self.adj_list[u].append((v, weight))
        if not self.directed:
            self.adj_list[v].append((u, weight))

    def remove_edge(self, u, v):
        """Удалить ребро."""
        if u in self.adj_list:
            self.adj_list[u] = [(nb, w) for nb, w in self.adj_list[u] if nb != v]
        if not self.directed and v in self.adj_list:
            self.adj_list[v] = [(nb, w) for nb, w in self.adj_list[v] if nb != u]

    def get_vertices(self):
        """Получить список вершин."""
        return list(self.adj_list.keys())

    def get_edges(self):
        """Получить список рёбер."""
        edges = []
        for u in self.adj_list:
            for v, w in self.adj_list[u]:
                if self.directed or (v, u, w) not in edges:
                    edges.append((u, v, w))
        return edges

    def print_graph(self):
        """Вывести граф."""
        print(f"Вершины: {self.get_vertices()}")
        print("Рёбра:")
        for u, v, w in self.get_edges():
            print(f"  {u} --({w})--> {v}")

    def dfs(self, start):
        """Обход в глубину."""
        visited = set()
        order = []
        stack = [start]

        while stack:
            v = stack.pop()
            if v not in visited:
                visited.add(v)
                order.append(v)
                for neighbor, _ in reversed(self.adj_list.get(v, [])):
                    if neighbor not in visited:
                        stack.append(neighbor)

        return order

    def bfs(self, start):
        """Обход в ширину."""
        visited = set()
        order = []
        queue = [start]
        visited.add(start)

        while queue:
            v = queue.pop(0)
            order.append(v)
            for neighbor, _ in self.adj_list.get(v, []):
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)

        return order

    def dijkstra(self, start, end):
        """Алгоритм Дейкстры."""
        distances = {v: float('inf') for v in self.adj_list}
        distances[start] = 0
        previous = {v: None for v in self.adj_list}
        unvisited = set(self.adj_list.keys())

        while unvisited:
            current = None
            min_dist = float('inf')
            for v in unvisited:
                if distances[v] < min_dist:
                    min_dist = distances[v]
                    current = v

            if current is None:
                break
            if current == end:
                break

            unvisited.remove(current)

            for neighbor, weight in self.adj_list[current]:
                new_dist = distances[current] + weight
                if new_dist < distances[neighbor]:
                    distances[neighbor] = new_dist
                    previous[neighbor] = current

        if distances[end] == float('inf'):
            return None, None

        path = []
        v = end
        while v is not None:
            path.append(v)
            v = previous[v]
        path.reverse()

        return distances[end], path


# =============================================================================
# ЗАДАНИЕ 2: Приложение с диалоговым циклом
# =============================================================================

def get_int_input(prompt):
    """Безопасный ввод целого числа."""
    while True:
        value = input(prompt).strip()
        if value == '':
            print("Ошибка: введено пустое значение.")
            continue
        try:
            return int(value)
        except ValueError:
            print(f"Ошибка: '{value}' — не число.")


def build_graph_004():
    """Граф из картинки 004.png (ориентированный)."""
    g = Graph(directed=True)
    g.add_edge(1, 2, 9)
    g.add_edge(1, 3, 2)
    g.add_edge(2, 4, 4)
    g.add_edge(2, 5, 12)
    g.add_edge(3, 2, 6)
    g.add_edge(3, 5, 28)
    g.add_edge(3, 6, 10)
    g.add_edge(4, 5, 16)
    g.add_edge(4, 7, 19)
    g.add_edge(5, 7, 3)
    g.add_edge(6, 5, 15)
    g.add_edge(6, 7, 25)
    return g


def build_graph_014():
    """Граф из картинки 014.png (неориентированный)."""
    g = Graph(directed=False)
    g.add_edge(1, 5, 3)
    g.add_edge(1, 6, 4)
    g.add_edge(2, 5, 1)
    g.add_edge(2, 3, 3)
    g.add_edge(2, 7, 15)
    g.add_edge(3, 6, 10)
    g.add_edge(3, 7, 6)
    g.add_edge(3, 8, 1)
    g.add_edge(4, 7, 1)
    g.add_edge(4, 8, 2)
    g.add_edge(5, 6, 9)
    g.add_edge(6, 7, 7)
    return g


def task_1_demo():
    """Демонстрация Задания 1: работа с классом Graph."""
    print("\n" + "=" * 60)
    print("ЗАДАНИЕ 1: Демонстрация класса Graph")
    print("=" * 60)

    # Создаём граф
    g = Graph(directed=False)
    g.add_edge(1, 2, 5)
    g.add_edge(1, 3, 10)
    g.add_edge(2, 3, 3)
    g.add_edge(2, 4, 7)
    g.add_edge(3, 4, 2)

    print("\n1. Создан неориентированный граф:")
    g.print_graph()

    print("\n2. Обход в глубину (DFS) от вершины 1:")
    print(f"   Порядок: {g.dfs(1)}")

    print("\n3. Обход в ширину (BFS) от вершины 1:")
    print(f"   Порядок: {g.bfs(1)}")

    print("\n4. Кратчайший путь от 1 до 4 (Дейкстра):")
    dist, path = g.dijkstra(1, 4)
    print(f"   Путь: {path}, длина: {dist}")

    print("\n5. Удаляем ребро 2-3:")
    g.remove_edge(2, 3)
    g.print_graph()


def task_2_app():
    """Задание 2: Приложение с диалоговым циклом."""
    print("\n" + "=" * 60)
    print("ЗАДАНИЕ 2: Приложение с диалоговым циклом")
    print("=" * 60)

    # а) Инициализация графов — создаём оба сразу
    print("\nа) Инициализация графов:")
    g_004 = build_graph_004()
    g_014 = build_graph_014()

    # Текущий граф, с которым работаем
    current_graph = g_014
    current_name = "014 (неориентированный)"

    print(f"   Граф 004 (ориентированный): {len(g_004.get_vertices())} вершин")
    print(f"   Граф 014 (неориентированный): {len(g_014.get_vertices())} вершин")
    print(f"\n   По умолчанию выбран граф: {current_name}")

    # б) Диалоговый цикл
    print("\nб) Диалоговый цикл с пользователем:")

    while True:
        print("\n--- МЕНЮ ---")
        print("1. Выбрать граф для работы")
        print("2. Показать текущий граф")
        print("3. Обход в глубину (DFS)")
        print("4. Обход в ширину (BFS)")
        print("5. Кратчайший путь (Дейкстра)")
        print("6. Добавить ребро")
        print("7. Удалить ребро")
        print("0. Выход")

        choice = get_int_input("Выбор: ")

        if choice == 1:
            print("\nДоступные графы:")
            print("1. Граф 004 (ориентированный, вершины 1-7)")
            print("2. Граф 014 (неориентированный, вершины 1-8)")
            g_choice = get_int_input("Выберите граф: ")
            if g_choice == 1:
                current_graph = g_004
                current_name = "004 (ориентированный)"
                print(f"Выбран граф: {current_name}")
            elif g_choice == 2:
                current_graph = g_014
                current_name = "014 (неориентированный)"
                print(f"Выбран граф: {current_name}")
            else:
                print("Неверный выбор, остался текущий граф.")

        elif choice == 2:
            print(f"\nТекущий граф: {current_name}")
            current_graph.print_graph()

        elif choice == 3:
            start = get_int_input("Начальная вершина: ")
            print(f"DFS от {start}: {current_graph.dfs(start)}")

        elif choice == 4:
            start = get_int_input("Начальная вершина: ")
            print(f"BFS от {start}: {current_graph.bfs(start)}")

        elif choice == 5:
            start = get_int_input("Начальная вершина: ")
            end = get_int_input("Конечная вершина: ")
            dist, path = current_graph.dijkstra(start, end)
            if path:
                print(f"Путь: {path}, длина: {dist}")
            else:
                print("Пути нет.")

        elif choice == 6:
            u = get_int_input("Вершина u: ")
            v = get_int_input("Вершина v: ")
            w = get_int_input("Вес: ")
            current_graph.add_edge(u, v, w)
            print(f"Ребро {u}-{v} с весом {w} добавлено.")

        elif choice == 7:
            u = get_int_input("Вершина u: ")
            v = get_int_input("Вершина v: ")
            current_graph.remove_edge(u, v)
            print(f"Ребро {u}-{v} удалено.")

        elif choice == 0:
            print("Выход из диалогового режима.")
            break

        else:
            print("Неверный пункт меню.")


def task_4():
    """Задание 4: Найти кратчайший путь на графе 004 от 1 до 7."""
    print("\n" + "=" * 60)
    print("ЗАДАНИЕ 4: Кратчайший путь на графе 004 (1 -> 7)")
    print("=" * 60)

    g = build_graph_004()
    print("\nГраф 004.png (ориентированный):")
    g.print_graph()

    dist, path = g.dijkstra(1, 7)
    print(f"\nКратчайший путь от 1 до 7: {path}")
    print(f"Длина пути: {dist}")


def task_5():
    """Задание 5: Алгоритм Дейкстры на графе 014 (3 -> 8)."""
    print("\n" + "=" * 60)
    print("ЗАДАНИЕ 5: Дейкстра на графе 014 (3 -> 8)")
    print("=" * 60)

    g = build_graph_014()
    print("\nГраф 014.png (неориентированный):")
    g.print_graph()

    dist, path = g.dijkstra(3, 8)
    print(f"\nКратчайший путь от 3 до 8: {path}")
    print(f"Длина пути: {dist}")


def task_6():
    """Задание 6: Реализовать алгоритм поиска кратчайшего пути."""
    print("\n" + "=" * 60)
    print("ЗАДАНИЕ 6: Демонстрация алгоритма Дейкстры")
    print("=" * 60)

    g = build_graph_014()
    print("\nГраф 014.png (неориентированный):")
    g.print_graph()

    print("\nНайдём кратчайшие пути от вершины 3 до всех остальных:")
    for end in [1, 2, 4, 5, 6, 7, 8]:
        dist, path = g.dijkstra(3, end)
        if path:
            print(f"  3 -> {end}: путь {path}, длина {dist}")
        else:
            print(f"  3 -> {end}: пути нет")


def main():
    print("=" * 60)
    print("ЛАБОРАТОРНАЯ РАБОТА №7: Алгоритмы на графах")
    print("Вариант 4")
    print("=" * 60)

    # Выполняем задания по порядку
    task_1_demo()
    task_2_app()
    task_4()
    task_5()
    task_6()

    print("\n" + "=" * 60)
    print("Все задания выполнены!")
    print("=" * 60)


if __name__ == "__main__":
    main()