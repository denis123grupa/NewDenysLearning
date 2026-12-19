class Animal:
    def __init__(self, name, age, species):
        self.name = name
        self.age = age
        self.species = species

    def __str__(self):
        return f"Name: {self.name}, age: {self.age}, species: {self.species}"


class Mammal(Animal):
    def __init__(self, name, age, species, fur_color):
        super().__init__(name, age, species)
        self.fur_color = fur_color

    def __str__(self):
        return f"{super().__str__()}, fur color: {self.fur_color}"


class Zoo:
    def __init__(self, name):
        self.name = name
        self.animals = {}

    def add_animal(self, animal):
        self.animals[animal.name] = animal

    def find_animal(self, name):
        return self.animals.get(name)

    def remove_animal(self, name):
        animal = self.find_animal(name)
        if animal is not None:
            del self.animals[name]

    def __str__(self):
        result = f"Zoo: {self.name}\n"

        for animal in self.animals.values():
            result += str(animal) + "\n"

        return result


animal1 = Mammal('Simba', 5, 'Lion', 'Golden')
animal2 = Mammal('Marty', 8, 'Zebra', 'Black and white')
animal3 = Mammal('Baloo', 10, 'Bear', 'Brown')

zoo = Zoo('City Zoo')

zoo.add_animal(animal1)
zoo.add_animal(animal2)
zoo.add_animal(animal3)

print(zoo)

assert str(zoo.find_animal('Simba')) == str(animal1)
assert zoo.find_animal('Unknown') is None
assert isinstance(zoo.find_animal('Marty'), Mammal)

zoo.remove_animal('Marty')

print(zoo)

zoo.remove_animal('Marty')