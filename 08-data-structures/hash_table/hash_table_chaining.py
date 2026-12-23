class HashTable:

    def __init__(self, capacity=5):
        self.capacity = capacity
        self.table = [[] for _ in range(capacity)]

    def _index(self, key):
        return hash(key) % self.capacity

    def put(self, key, value):

        index = self._index(key)
        bucket = self.table[index]

        for i, (stored_key, stored_value) in enumerate(bucket):

            if stored_key == key:
                bucket[i] = (key, value)
                return

        bucket.append((key, value))

    def get(self, key):

        index = self._index(key)
        bucket = self.table[index]

        for stored_key, value in bucket:

            if stored_key == key:
                return value

        raise KeyError(key)

    def delete(self, key):

        index = self._index(key)
        bucket = self.table[index]

        for i, (stored_key, value) in enumerate(bucket):

            if stored_key == key:
                del bucket[i]
                return

        raise KeyError(key)

ht = HashTable()

ht.put("apple", 200)
ht.put("apple", 150)

ht.put("orange", 200)
ht.put("banana", 300)

print(ht.get("apple"))

ht.delete("apple")