class Node:
    """Узел дерева."""
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None
        self.height = 1  # Высота нужна для AVL-дерева


class AVLTree:
    """Класс AVL-дерева (оно же является БДП из задания 1)."""
    
    def __init__(self):
        self.root = None

    # ========== Вспомогательные методы для AVL ==========
    
    def get_height(self, node):
        """Возвращает высоту узла."""
        if node is None:
            return 0
        return node.height

    def get_balance(self, node):
        """Возвращает разность высот левого и правого поддерева."""
        if node is None:
            return 0
        return self.get_height(node.left) - self.get_height(node.right)

    def right_rotate(self, y):
        """Малый правый поворот."""
        x = y.left
        T2 = x.right

        x.right = y
        y.left = T2

        y.height = max(self.get_height(y.left), self.get_height(y.right)) + 1
        x.height = max(self.get_height(x.left), self.get_height(x.right)) + 1
        
        return x

    def left_rotate(self, x):
        """Малый левый поворот."""
        y = x.right
        T2 = y.left

        y.left = x
        x.right = T2

        x.height = max(self.get_height(x.left), self.get_height(x.right)) + 1
        y.height = max(self.get_height(y.left), self.get_height(y.right)) + 1
        
        return y

    # ========== Задание 1: Основные операции БДП ==========

    def insert(self, node, value):
        """Вставка элемента в дерево (с балансировкой AVL)."""
        # 1. Обычная вставка как в БДП
        if node is None:
            return Node(value)

        if value < node.value:
            node.left = self.insert(node.left, value)
        elif value > node.value:
            node.right = self.insert(node.right, value)
        else:
            # Элементы различны, дубликаты не вставляем
            return node 

        # 2. Обновляем высоту узла
        left_h = self.get_height(node.left)
        right_h = self.get_height(node.right)
        node.height = 1 + max(left_h, right_h)

        # 3. Проверяем баланс и делаем повороты если нужно
        balance = self.get_balance(node)

        # Случай Левый-Левый
        if balance > 1 and value < node.left.value:
            return self.right_rotate(node)

        # Случай Правый-Правый
        if balance < -1 and value > node.right.value:
            return self.left_rotate(node)

        # Случай Левый-Правый
        if balance > 1 and value > node.left.value:
            node.left = self.left_rotate(node.left)
            return self.right_rotate(node)

        # Случай Правый-Левый
        if balance < -1 and value < node.right.value:
            node.right = self.right_rotate(node.right)
            return self.left_rotate(node)

        return node

    def search(self, node, value):
        """Поиск узла по значению."""
        if node is None or node.value == value:
            return node

        if value < node.value:
            return self.search(node.left, value)
        
        return self.search(node.right, value)

    def get_min_value_node(self, node):
        """Поиск узла с минимальным значением (нужен для удаления)."""
        current = node
        while current.left is not None:
            current = current.left
        return current

    def delete(self, node, value):
        """Удаление элемента из дерева (с балансировкой AVL)."""
        if node is None:
            return node

        if value < node.value:
            node.left = self.delete(node.left, value)
        elif value > node.value:
            node.right = self.delete(node.right, value)
        else:
            # Случай 1 и 2: у узла 0 или 1 потомок
            if node.left is None:
                temp = node.right
                node = None
                return temp
            elif node.right is None:
                temp = node.left
                node = None
                return temp

            # Случай 3: у узла 2 потомка
            # Берем наименьший элемент из правого поддерева
            temp = self.get_min_value_node(node.right)
            node.value = temp.value
            node.right = self.delete(node.right, temp.value)

        if node is None:
            return node

        # Обновляем высоту
        left_h = self.get_height(node.left)
        right_h = self.get_height(node.right)
        node.height = 1 + max(left_h, right_h)

        # Балансировка после удаления
        balance = self.get_balance(node)

        if balance > 1 and self.get_balance(node.left) >= 0:
            return self.right_rotate(node)

        if balance < -1 and self.get_balance(node.right) <= 0:
            return self.left_rotate(node)

        if balance > 1 and self.get_balance(node.left) < 0:
            node.left = self.left_rotate(node.left)
            return self.right_rotate(node)

        if balance < -1 and self.get_balance(node.right) > 0:
            node.right = self.right_rotate(node.right)
            return self.left_rotate(node)

        return node

    # ========== Обходы дерева ==========

    def in_order(self, node, result):
        """Симметричный обход (левый -> корень -> правый)."""
        if node is not None:
            self.in_order(node.left, result)
            result.append(node.value)
            self.in_order(node.right, result)

    def pre_order(self, node, result):
        """Прямой обход (корень -> левый -> правый)."""
        if node is not None:
            result.append(node.value)
            self.pre_order(node.left, result)
            self.pre_order(node.right, result)

    def post_order(self, node, result):
        """Обратный обход (левый -> правый -> корень)."""
        if node is not None:
            self.post_order(node.left, result)
            self.post_order(node.right, result)
            result.append(node.value)

    # ========== Дополнительные методы задания 1 ==========

    def is_empty(self):
        """Проверка пустоты дерева."""
        return self.root is None

    def get_tree_height(self):
        """Определение высоты всего бинарного дерева."""
        return self.get_height(self.root)

    def print_tree(self, node, level=0):
        """Печать бинарного дерева на экран (повернутое на 90 градусов)."""
        if node is not None:
            # Сначала печатаем правое поддерево (оно будет сверху)
            self.print_tree(node.right, level + 1)
            # Потом печатаем текущий узел с отступом
            print("    " * level + str(node.value))
            # Потом печатаем левое поддерево (оно будет снизу)
            self.print_tree(node.left, level + 1)

    # ========== Задание 3 (Вариант 24) ==========
    
    def get_min_subtree_root(self, node):
        """
        Возвращает поддерево, вершиной которого является минимальный элемент дерева.
        В БДП минимальный элемент - это самый левый узел.
        """
        if node is None:
            return None
        
        current = node
        # Идем строго влево, пока можем
        while current.left is not None:
            current = current.left
            
        return current


# ========== Демонстрация работы ==========
if __name__ == "__main__":
    tree = AVLTree()
    
    # 1. Формирование бинарного дерева
    elements = [10, 20, 30, 40, 50, 25]
    print("=== Формирование дерева ===")
    print("Добавляем элементы:", elements)
    for el in elements:
        tree.root = tree.insert(tree.root, el)

    # 2. Проверка пустоты
    print("\n=== Проверка пустоты ===")
    print("Дерево пустое?", tree.is_empty())

    # 3. Высота дерева
    print("\n=== Высота дерева ===")
    print("Высота дерева:", tree.get_tree_height())

    # 4. Печать дерева на экран
    print("\n=== Печать дерева на экран ===")
    tree.print_tree(tree.root)

    # 5. Обходы дерева
    print("\n=== Обходы дерева ===")
    
    res_in = []
    tree.in_order(tree.root, res_in)
    print("Симметричный обход (отсортирован):", res_in)

    res_pre = []
    tree.pre_order(tree.root, res_pre)
    print("Прямой обход:", res_pre)

    res_post = []
    tree.post_order(tree.root, res_post)
    print("Обратный обход:", res_post)

    # 6. Поиск элемента
    print("\n=== Поиск элемента ===")
    val_to_find = 25
    found_node = tree.search(tree.root, val_to_find)
    if found_node:
        print(f"Элемент {val_to_find} найден")
    else:
        print(f"Элемент {val_to_find} не найден")

    # 7. Задание 3: Вернуть поддерево с минимальным элементом
    print("\n=== Задание 3: Поддерево минимального элемента ===")
    min_subtree_node = tree.get_min_subtree_root(tree.root)
    if min_subtree_node:
        print(f"Минимальный элемент дерева: {min_subtree_node.value}")
        
        # Печатаем это поддерево
        print("Это поддерево выглядит так:")
        tree.print_tree(min_subtree_node)

    # 8. Удаление элемента
    print("\n=== Удаление элемента ===")
    val_to_del = 30
    print(f"Удаляем элемент {val_to_del}")
    tree.root = tree.delete(tree.root, val_to_del)
    
    res_after_del = []
    tree.in_order(tree.root, res_after_del)
    print("Дерево после удаления (симметричный обход):", res_after_del)
    
    print("\nДерево после удаления:")
    tree.print_tree(tree.root)