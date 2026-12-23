class HashTable:
    def __init__(self, size=10):
        self.size = size
        self.table = [[] for _ in range(size)]

    def hash_function(self, key):
        total = 0

        for char in str(key):
            total += ord(char)

        return total % self.size

    def put(self, key, value):
        index = self.hash_function(key)

        # Update existing key
        for pair in self.table[index]:
            if pair[0] == key:
                pair[1] = value
                return

        # Add new key-value pair
        self.table[index].append([key, value])

    def get(self, key):
        index = self.hash_function(key)

        for pair in self.table[index]:
            if pair[0] == key:
                return pair[1]

        return None

    def delete(self, key):
        index = self.hash_function(key)

        for pair in self.table[index]:
            if pair[0] == key:
                self.table[index].remove(pair)
                return True

        return False

    def contains(self, key):
        return self.get(key) is not None


# Example
ht = HashTable()

ht.put("name", "Alice")
ht.put("age", 20)

print(ht.get("name"))
print(ht.get("age"))

print(ht.contains("name"))
print(ht.contains("city"))

ht.delete("age")

print(ht.get("age"))