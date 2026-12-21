from abc import ABC, abstractmethod


class Storage(ABC):

    @abstractmethod
    def save(self, data):
        pass

    @abstractmethod
    def load(self):
        pass


class MemoryStorage(Storage):

    def __init__(self):
        self.data = None

    def save(self, data):
        self.data = data

    def load(self):
        return self.data


class FileStorage(Storage):

    def __init__(self, filename):
        self.filename = filename

    def save(self, data):
        with open(self.filename, "w") as file:
            file.write(data)

    def load(self):
        with open(self.filename, "r") as file:
            return file.read()
def backup(storage, data):
    storage.save(data)


memory = MemoryStorage()

backup(memory, "Important data")

print(memory.load())


file_storage = FileStorage("backup.txt")

backup(file_storage, "Important data")