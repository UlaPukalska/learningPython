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

# dogs = [Dog("Buddy", 3), Dog("Luna", 2), Dog("Max", 25)]

# dogs[0].rename("Rocky")

# for dog in dogs:
#     dog.bark()
#     dog.birthday()
#     dog.special_bark()

def dogsByAgeDesc(dogs):
    dogs_sorted = sorted(dogs, key=lambda dog: dog.age, reverse=True)
    return dogs_sorted

if __name__ == "__main__":
    dogs = []

    n = int(input("How many dogs do you want to create? "))

    for i in range(n):
        name = input(f"Enter the name of dog {i+1}: ")
        age = int(input(f"Enter the age of dog {i+1}: "))
        dogs.append(Dog(name, age))

    dogsByAge = dogsByAgeDesc(dogs)
    
    print("\nDog Details and Actions:\n")

    for dog in dogs:
        dog.bark()
        dog.birthday()
        dog.special_bark()
    
    dogsByAge[0].rename("Senior Doggo")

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