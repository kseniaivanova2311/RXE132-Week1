class Animal:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print(f"Minu nimi on {self.name} ja ma olen {self.age}-aastane.")

    def eat(self):
        print(f"{self.name} sööb.")

    def sleep(self):
        print(f"{self.name} magab.")


class Dog(Animal):
    def __init__(self, name, age, breed):
        super().__init__(name, age)
        self.breed = breed

    def bark(self):
        print(f"{self.name} ütleb: Auh-auh!")

    def meet(self, other):
        if isinstance(other, Cat):
            print(f"{self.name} ajab {other.name}t taga!")
        else:
            print(f"{self.name} tahab mängida!")


class Cat(Animal):
    def __init__(self, name, age, color):
        super().__init__(name, age)
        self.color = color

    def meow(self):
        print(f"{self.name} ütleb: Mjäu-mjäu!")

    def meet(self, other):
        if isinstance(other, Dog):
            print(f"{self.name} jookseb {other.name}i eest ära!")
        else:
            print(f"{self.name} on uudishimulik!")


dog = Dog("Aleks", 3, "Kuldne retriiver")
cat = Cat("Arabella", 2, "Oranž")

dog.introduce()
cat.introduce()

dog.bark()
cat.meow()

dog.eat()
cat.sleep()

dog.meet(cat)
cat.meet(dog)