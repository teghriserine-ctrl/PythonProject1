#classmethods
from datetime import date

class Student:
    num_std = 0

    def __init__(self, name, age=0, course=None):
        self.__name = name
        self.__age = age
        self.__course = course
        Student.num_std += 1

    def describe(self):
        print(f"My name is {self.__name}, I am {self.__age} years old and I have courses on {self.__course}.")

    @classmethod  #sa remplace l'appel au constructeur __init__ psqu'on peut l'appeler qu'une seule fois .
    def InitFromBirthYear(cls, name, birthYear):
        return cls(name, date.today().year - birthYear)






#============================================================================

class math:
    @staticmethod
    def add(a, b):
        return a + b
    @staticmethod
    def add5(a):
        return a + 5
    @staticmethod
    def add10(a):
        return a + 10
    @staticmethod
    def PI():
        return 3.14

class pizza:
    def __init__(self, ingredients, radius=0 ):
        self.ingredients = ingredients
        self.radius = radius

    @classmethod
    def veg(cls):
        return cls(["tomate", "olive" , "poivre"] )

    @classmethod
    def margerita(cls):
        return cls(["mozarilla" , "fromage rouge" , "grulliere"])
    @staticmethod
    def circle_area(radius):
        return radius ** 2 * math.PI()

    # ou d'une methode de display plus simple pour erray :
    # def __str__(self):
    # return f"les ingrediants de la pizza sont: {self.ingrediants}"
    # on l'appel en objet avec : print(pizza1,pizza2,pizza3)

pizza1=pizza({'olive', 'poivre'})
pizza2=pizza.veg()
pizza3=pizza.margerita()

print(f"les ingrediants de la pizza 1 sont:{pizza1.ingredients} et sont area est: {pizza1.circle_area(4)}" )
print(f"les ingrediants de la pizza 2 sont:{pizza2.ingredients} et sont area est: {pizza1.circle_area(6)}" )
print(f"les ingrediants de la pizza 3 sont:{pizza3.ingredients} et sont area est: {pizza1.circle_area(8)}" )







