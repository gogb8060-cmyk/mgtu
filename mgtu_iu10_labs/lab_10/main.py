# =====================================================
# Лабораторная работа №10. Динамическое программирование
# Вариант 24
# =====================================================


# -----------------------------------------------------
# 1. Числа Фибоначчи (три способа)
# -----------------------------------------------------

# Способ 1: обычная рекурсия (медленная, O(2^n))
def fib_recursive(n):
    if n <= 1:
        return n
    return fib_recursive(n - 1) + fib_recursive(n - 2)


# Способ 2: рекурсия с мемоизацией (кэш в словаре)
def fib_memo(n, cache=None):
    if cache is None:
        cache = {}
    if n <= 1:
        return n
    if n in cache:
        return cache[n]
    cache[n] = fib_memo(n - 1, cache) + fib_memo(n - 2, cache)
    return cache[n]


# Способ 3: итеративное (восходящее ДП, O(n))
def fib_iter(n):
    if n <= 1:
        return n
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b


# -----------------------------------------------------
# 2. Задача о рюкзаке (0/1, целочисленный)
# -----------------------------------------------------
def knapsack(weights, costs, capacity):
    n = len(weights)
    # dp[i][w] - макс. стоимость при первых i предметах и весе не более w
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        w_item = weights[i - 1]
        c_item = costs[i - 1]
        for w in range(capacity + 1):
            # по умолчанию не берём предмет
            dp[i][w] = dp[i - 1][w]
            # если предмет влезает - пробуем взять
            if w_item <= w:
                take = dp[i - 1][w - w_item] + c_item
                if take > dp[i][w]:
                    dp[i][w] = take

    # восстановление ответа: какие предметы взяли
    taken = []
    w = capacity
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:
            taken.append(i)
            w -= weights[i - 1]
    taken.reverse()

    return dp[n][capacity], taken


# -----------------------------------------------------
# 3. Наибольшая общая подпоследовательность (LCS)
# -----------------------------------------------------
def lcs(s1, s2):
    n = len(s1)
    m = len(s2)
    # dp[i][j] - длина LCS для s1[:i] и s2[:j]
    dp = [[0] * (m + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        for j in range(1, m + 1):
            if s1[i - 1] == s2[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])

    # восстановление самой подпоследовательности
    result = []
    i, j = n, m
    while i > 0 and j > 0:
        if s1[i - 1] == s2[j - 1]:
            result.append(s1[i - 1])
            i -= 1
            j -= 1
        elif dp[i - 1][j] > dp[i][j - 1]:
            i -= 1
        else:
            j -= 1
    result.reverse()
    return dp[n][m], "".join(result)


# -----------------------------------------------------
# 4. Наибольшая возрастающая подпоследовательность (LIS)
# -----------------------------------------------------
def lis(arr):
    n = len(arr)
    if n == 0:
        return 0, []

    # dp[i] - длина НВП, заканчивающейся в arr[i]
    dp = [1] * n
    prev = [-1] * n  # для восстановления ответа

    for i in range(1, n):
        for j in range(i):
            if arr[j] < arr[i] and dp[j] + 1 > dp[i]:
                dp[i] = dp[j] + 1
                prev[i] = j

    # находим индекс конца самой длинной подпоследовательности
    best_len = max(dp)
    idx = dp.index(best_len)

    # восстанавливаем
    result = []
    while idx != -1:
        result.append(arr[idx])
        idx = prev[idx]
    result.reverse()
    return best_len, result


# -----------------------------------------------------
# 5. Размен монет (минимальное число монет)
# -----------------------------------------------------
def coin_change(coins, amount):
    # dp[s] - минимальное число монет для суммы s
    INF = amount + 1
    dp = [INF] * (amount + 1)
    dp[0] = 0

    for s in range(1, amount + 1):
        for c in coins:
            if c <= s and dp[s - c] + 1 < dp[s]:
                dp[s] = dp[s - c] + 1

    if dp[amount] == INF:
        return -1  # размена нет
    return dp[amount]


# -----------------------------------------------------
# 6. Редакционное расстояние (Левенштейна)
# -----------------------------------------------------
def levenshtein(a, b):
    n = len(a)
    m = len(b)
    dp = [[0] * (m + 1) for _ in range(n + 1)]

    # базовые случаи
    for i in range(n + 1):
        dp[i][0] = i  # удаление i символов
    for j in range(m + 1):
        dp[0][j] = j  # вставка j символов

    for i in range(1, n + 1):
        for j in range(1, m + 1):
            if a[i - 1] == b[j - 1]:
                cost = 0
            else:
                cost = 1
            dp[i][j] = min(
                dp[i - 1][j] + 1,        # удаление
                dp[i][j - 1] + 1,        # вставка
                dp[i - 1][j - 1] + cost  # замена
            )
    return dp[n][m]


# -----------------------------------------------------
# 7. Минимальный путь в матрице
# -----------------------------------------------------
def min_path(grid):
    n = len(grid)
    m = len(grid[0])
    dp = [[0] * m for _ in range(n)]

    dp[0][0] = grid[0][0]
    for i in range(1, n):
        dp[i][0] = dp[i - 1][0] + grid[i][0]
    for j in range(1, m):
        dp[0][j] = dp[0][j - 1] + grid[0][j]

    for i in range(1, n):
        for j in range(1, m):
            dp[i][j] = grid[i][j] + min(dp[i - 1][j], dp[i][j - 1])
    return dp[n - 1][m - 1]


# -----------------------------------------------------
# 8. Умножение матриц (оптимальный порядок)
# -----------------------------------------------------
def matrix_chain_order(dims):
    n = len(dims) - 1
    # dp[i][j] - мин. число операций для умножения матриц с i по j
    dp = [[0] * n for _ in range(n)]

    for length in range(2, n + 1):
        for i in range(n - length + 1):
            j = i + length - 1
            dp[i][j] = float('inf')
            for k in range(i, j):
                cost = dp[i][k] + dp[k + 1][j] + dims[i] * dims[k + 1] * dims[j + 1]
                if cost < dp[i][j]:
                    dp[i][j] = cost

    return dp[0][n - 1]


# =====================================================
# Запуск всех задач с примерами
# =====================================================
if __name__ == "__main__":
    print("=" * 50)
    print("Лабораторная работа №10. Динамическое программирование")
    print("=" * 50)

    # 1. Фибоначчи
    n = 10
    print("\n1. Числа Фибоначчи (n = {})".format(n))
    print("   Рекурсия:    ", fib_recursive(n))
    print("   Мемоизация:  ", fib_memo(n))
    print("   Итеративно:  ", fib_iter(n))

    # 2. Рюкзак
    weights = [2, 3, 4, 5]
    costs = [3, 4, 5, 6]
    capacity = 8
    max_cost, items = knapsack(weights, costs, capacity)
    print("\n2. Задача о рюкзаке")
    print("   Макс. стоимость:", max_cost)
    print("   Взяты предметы:", items)

    # 3. LCS
    s1 = "ABCBDAB"
    s2 = "BDCABA"
    length, sequence = lcs(s1, s2)
    print("\n3. Наибольшая общая подпоследовательность")
    print("   Строки: '{}' и '{}'".format(s1, s2))
    print("   Длина LCS:", length)
    print("   LCS: '{}'".format(sequence))

    # 4. LIS
    arr = [10, 22, 9, 33, 21, 50, 41, 60]
    length, sequence = lis(arr)
    print("\n4. Наибольшая возрастающая подпоследовательность")
    print("   Массив:", arr)
    print("   Длина НВП:", length)
    print("   НВП:", sequence)

    # 5. Размен монет
    coins = [1, 2, 5]
    amount = 11
    min_coins = coin_change(coins, amount)
    print("\n5. Размен монет")
    print("   Номиналы:", coins)
    print("   Сумма:", amount)
    print("   Мин. число монет:", min_coins)

    # 6. Левенштейн
    a = "kitten"
    b = "sitting"
    distance = levenshtein(a, b)
    print("\n6. Редакционное расстояние")
    print("   Строки: '{}' и '{}'".format(a, b))
    print("   Расстояние Левенштейна:", distance)

    # 7. Минимальный путь в матрице
    grid = [
        [1, 3, 1],
        [1, 5, 1],
        [4, 2, 1],
    ]
    min_sum = min_path(grid)
    print("\n7. Минимальный путь в матрице")
    print("   Матрица:", grid)
    print("   Мин. сумма:", min_sum)

    # 8. Умножение матриц
    dims = [10, 20, 30, 40, 30]
    min_ops = matrix_chain_order(dims)
    print("\n8. Умножение матриц")
    print("   Размеры:", dims)
    print("   Мин. число операций:", min_ops)

    print("\n" + "=" * 50)
    print("Работа завершена.")