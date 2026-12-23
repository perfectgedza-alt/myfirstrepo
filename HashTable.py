class HashTable:
    def __init__(self):
        self._table = {}          # createTable()

    def isEmpty(self):
        return len(self._table) == 0

    def tableLength(self):
        return len(self._table)

    def insert(self, key, value):
        self._table[key] = value

    def delete(self, key):
        del self._table[key]

    def retrieve(self, key):
        return self._table.get(key)   # None if not found