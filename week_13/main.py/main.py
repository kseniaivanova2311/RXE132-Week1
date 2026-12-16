from animal import Animal, Cat, Dog

my_cat = Cat("Fluffy")
my_cat.meow()

my_dog = Dog("Rex")
my_dog.sleep()

neighbours_dog = Dog("Chilly")
neighbours_dog.sleep()


my_dog.dog_sees(neighbours_dog)
my_dog.dog_sees(my_cat)