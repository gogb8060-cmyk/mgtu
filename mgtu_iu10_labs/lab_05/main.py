import hashlib
import time

# ==========================================
# ЗАДАЧА 1. Хеш-таблица (Метод цепочек)
# ==========================================
class HashTableChaining:
    def __init__(self, size=10):
        self.size = size
        self.table = [[] for _ in range(self.size)]
        self.count = 0

    def _hash(self, key):
        return hash(key) % self.size

    def put(self, key, value):
        index = self._hash(key)
        bucket = self.table[index]
        
        for i in range(len(bucket)):
            k, v = bucket[i]
            if k == key:
                bucket[i] = (key, value)
                return
        
        bucket.append((key, value))
        self.count += 1
        
        if self.count / self.size > 0.7:
            self._resize()

    def get(self, key):
        index = self._hash(key)
        bucket = self.table[index]
        for k, v in bucket:
            if k == key:
                return v
        return None

    def remove(self, key):
        index = self._hash(key)
        bucket = self.table[index]
        for i in range(len(bucket)):
            k, v = bucket[i]
            if k == key:
                del bucket[i]
                self.count -= 1
                return True
        return False

    def _resize(self):
        old_table = self.table
        self.size *= 2
        self.table = [[] for _ in range(self.size)]
        self.count = 0
        for bucket in old_table:
            for k, v in bucket:
                self.put(k, v)


# ==========================================
# ЗАДАЧА 2. Хеш-таблица (Открытая адресация)
# ==========================================
class HashTableOpenAddressing:
    def __init__(self, size=10):
        self.size = size
        self.table = [None] * self.size
        self.DELETED = "DELETED_MARKER"
        self.count = 0

    def _hash(self, key):
        return hash(key) % self.size

    def put(self, key, value):
        index = self._hash(key)
        start_index = index
        
        while self.table[index] is not None and self.table[index] != self.DELETED:
            if self.table[index][0] == key:
                self.table[index] = (key, value)
                return
            index = (index + 1) % self.size
            if index == start_index: 
                return 

        self.table[index] = (key, value)
        self.count += 1

    def get(self, key):
        index = self._hash(key)
        start_index = index

        while self.table[index] is not None:
            if self.table[index] != self.DELETED and self.table[index][0] == key:
                return self.table[index][1]
            index = (index + 1) % self.size
            if index == start_index:
                break
        return None

    def remove(self, key):
        index = self._hash(key)
        start_index = index

        while self.table[index] is not None:
            if self.table[index] != self.DELETED and self.table[index][0] == key:
                self.table[index] = self.DELETED
                self.count -= 1
                return True
            index = (index + 1) % self.size
            if index == start_index:
                break
        return False


# ==========================================
# ЗАДАЧА 3. Блокчейн
# ==========================================
class Block:
    def __init__(self, index, data, prev_hash):
        self.index = index
        self.timestamp = time.time()
        self.data = data
        self.prev_hash = prev_hash
        self.hash = self._calc_hash()

    def _calc_hash(self):
        block_string = f"{self.index}{self.timestamp}{self.data}{self.prev_hash}"
        return hashlib.sha256(block_string.encode()).hexdigest()

class Blockchain:
    def __init__(self):
        self.chain = [Block(0, "Genesis Block", "0")]

    def add_block(self, data):
        prev_block = self.chain[-1]
        new_block = Block(len(self.chain), data, prev_block.hash)
        self.chain.append(new_block)

    def is_valid(self):
        for i in range(1, len(self.chain)):
            current = self.chain[i]
            prev = self.chain[i-1]
            if current.hash != current._calc_hash():
                return False
            if current.prev_hash != prev.hash:
                return False
        return True


# ==========================================
# ЗАДАЧИ 4-7. Функции со сложностью O(n)
# ==========================================
def check_intersection(arr1, arr2):
    set1 = set(arr1)
    for item in arr2:
        if item in set1:
            return True
    return False

def check_unique(arr):
    return len(set(arr)) == len(arr)

def find_pairs(arr, target_sum):
    seen = set()
    pairs = []
    for num in arr:
        complement = target_sum - num
        if complement in seen:
            pairs.append((complement, num))
        seen.add(num)
    return pairs

def check_anagrams(str1, str2):
    if len(str1) != len(str2):
        return False
    char_count = {}
    for char in str1:
        char_count[char] = char_count.get(char, 0) + 1
    for char in str2:
        if char not in char_count:
            return False
        char_count[char] -= 1
        if char_count[char] < 0:
            return False
    return True


# ==========================================
# ТЕСТИРОВАНИЕ (Для отчета и защиты)
# ==========================================
if __name__ == "__main__":
    print("--- Задача 1: Метод цепочек ---")
    ht1 = HashTableChaining(5)
    ht1.put("apple", 100)
    ht1.put("banana", 200)
    ht1.put("apple", 150)  # Обновление
    print(f"Значение 'apple': {ht1.get('apple')}")
    ht1.remove("banana")
    print(f"Значение 'banana' после удаления: {ht1.get('banana')}")

    print("\n--- Задача 2: Открытая адресация ---")
    ht2 = HashTableOpenAddressing(5)
    ht2.put("key1", "value1")
    ht2.put("key2", "value2")
    print(f"Значение 'key1': {ht2.get('key1')}")
    ht2.remove("key1")
    print(f"Значение 'key1' после удаления: {ht2.get('key1')}")
    print(f"Значение 'key2' (не пострадало): {ht2.get('key2')}")

    print("\n--- Задача 3: Блокчейн ---")
    bc = Blockchain()
    bc.add_block("Block 1: Transfer 10 coins")
    bc.add_block("Block 2: Transfer 20 coins")
    print(f"Цепочка валидна? {bc.is_valid()}")
    # Проверка подделки
    bc.chain[1].data = "HACKED DATA"
    print(f"Цепочка валидна после взлома? {bc.is_valid()}")

    print("\n--- Задачи 4-7: Функции ---")
    arr1 = [1, 2, 3, 4]
    arr2 = [4, 5, 6]
    print(f"4. Пересечение массивов {arr1} и {arr2}: {check_intersection(arr1, arr2)}")
    
    arr3 = [1, 2, 3, 2]
    print(f"5. Уникальны ли элементы в {arr3}? {check_unique(arr3)}")
    
    arr4 = [2, 4, 3, 5, 7, 1]
    print(f"6. Пары с суммой 6 в {arr4}: {find_pairs(arr4, 6)}")
    
    s1 = "listen"
    s2 = "silent"
    print(f"7. Строки '{s1}' и '{s2}' - анаграммы? {check_anagrams(s1, s2)}")