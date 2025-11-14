class Storage:
    def __init__(self, storage_path):
        self.storage_path = storage_path

    def save_data(self, data):
        with open(self.storage_path, 'a') as file:
            file.write(data + '\n')

    def load_data(self):
        with open(self.storage_path, 'r') as file:
            return file.readlines()