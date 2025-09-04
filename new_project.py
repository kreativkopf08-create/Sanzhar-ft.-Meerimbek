class Father:
    def __init__(self,name,age):
        self.name = name
        self.age = age
    def info(self):
        return f'Меня зовут {self.name}, мне {self.age} лет'

class Meka:
    def __init__(self):
        super().__init__("Meka",14)