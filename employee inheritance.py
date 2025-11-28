class person:
    def __init__(self, name, id):
        self.name = name
        self.id = id
    def display(self):
        print(self.name)
        print(self.id)
class worker(person):
    def __init__(self, name, id, salary, status):
        self.salary = salary
        self.status = status
        
        person.__init__(self, name, id)
n = worker('natsu', 2137528, 0, 'dragon slayer')
n.display()