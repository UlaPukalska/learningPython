class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def bark(self):
        print(f"{self.name} says Woof!")
    
    def birthday(self):
        self.age += 1
        print(f"{self.name} is now {self.age} years old!")

    def rename(self, new_name):
        old_name = self.name
        self.name = new_name
        print(f"{old_name} new name is {self.name}")
    
    def special_bark(self):
        if self.age > 5:
            self.bark()

def dogsByAgeDesc(dogs):
    dogs_sorted = sorted(dogs, key=lambda dog: dog.age, reverse=True)
    return dogs_sorted

if __name__ == "__main__":
    dogs = []
    noOfDogs = int(input("Enter number of dogs you want to create: "))
    for i in range(noOfDogs):
        name = input(f"Enter the name of dog {i+1}: ")
        age = int(input(f"Enter the age of dog {i+1}: "))
        dogs.append(Dog(name, age))

    n = int(input("""Choose an action:
    1) Bark all dogs
    2) Celebrate birthdays
    3) Rename oldest dog
    4) Show all dogs
    5) Exit"""))

    while n != 5:
        if n == 1:
            for dog in dogs:
                dog.bark()
        elif n == 2:
            for dog in dogs:
                dog.birthday()
        elif n == 3:
            if dogs:
                oldest_dog = dogsByAgeDesc(dogs)[0]
                new_name = input(f"Enter new name for the oldest dog ({oldest_dog.name}): ")
                oldest_dog.rename(new_name)
            else:
                print("No dogs available to rename.")
        elif n == 4:
            for dog in dogs:
                print(f"{dog.name}, Age: {dog.age}")
        else:
            print("Invalid choice. Please try again.")
        n = int(input("""Choose an action:
            1) Bark all dogs
            2) Celebrate birthdays
            3) Rename oldest dog
            4) Show all dogs
            5) Exit"""))
        
# Zadanie do Ciebie w ramach Krok 6 (next level)

# Zrób tak, żeby użytkownik mógł wprowadzać dowolną liczbę akcji na psach w pętli, np.:

# Choose an action:
# 1) Bark all dogs
# 2) Celebrate birthdays
# 3) Rename oldest dog
# 4) Show all dogs
# 5) Exit


# Program powinien działać dopóki użytkownik nie wybierze 5

# Każda opcja wywołuje odpowiednie metody psów

# 💡 To już będzie mini terminalowy symulator psów – mega praktyczne i pokaże Twoją kontrolę nad obiektami i pętlami w Pythonie.