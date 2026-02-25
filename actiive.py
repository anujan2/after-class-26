class Dog:

   
    animal_type = "Mammal"

   
    def __init__(self, breed, age):
        self.breed = breed
        self.age = age

  
    def display_info(self):
        print("Animal Type:", Dog.animal_type)
        print("Breed:", self.breed)
        print("Age:", self.age)
        print("---------------------")



dog1 = Dog("Golden Retriever", 3)
dog2 = Dog("German Shepherd", 5)
dog3 = Dog("Bulldog", 2)


dog1.display_info()
dog2.display_info()
dog3.display_info()