#!/usr/bin/env python3
class Plant:

    def __init__(self, name : str, height : float, age : int) :
        self.name = name
        if height < 0 :
             print("height can't be negative")
             self._height = 0
        else:
            self._height = height
        if age < 0:
             print("age can't be negative")
             self._age = 0
        else:
             self._age = age
    def age(self) -> None :
             self._age += 1
    def grow(self) -> None :
             self._height = self._height + 2.1
    def show(self) -> None:
        print(f"Created {self.name}: {self._height:.1f}cm, {self._age} days old ")


    def set_height(self, value : float) -> None :
        if value < 0 :
            print(f"{self.name} : Error, height can't be negative")
            print("Height update rejected")
        else:
            self._height = value
            print(f"Height updated : {self._height:.1f}cm")

    def set_age(self, value : int) -> None:
            if value < 0 :
                print(f"{self.name} : Error, age can't be negative")
                print("age update rejected")
            else:
                self._age = value
                print(f"age updated : {self._age} days old")

    def get_height(self) -> float:
        return self._height

    def get_age(self) -> int:
            return self._age
class Flower(Plant):
    def show(self) -> None:
            super().show()
            print(f"Color : {self.color}")


    def __init__(self, name : str, height : float, age : int, color : str):
          super().__init__(name, height, age)
          self.color = color
          self.bloom_status = False
          self.is_bloom()


    def bloom(self):
         print(f"[asking the {self.name} to bloom]")
         self.show()
         print(f"{self.name} is blooming beautifully!")
         self.bloom_status = True


    def is_bloom(self):
         if self.bloom_status:
              print(f"{self.name} is blooming beautifully!")
         else:
              print("Rose has not bloomed yet")


class Tree(Plant):
     def __init__(self, name : str, height : float, age : int, diameter : float):
          super().__init__(name, height, age)  
          self.diameter = diameter


     def show(self):
           super().show()
           print(f"{self.name} diameter : {self.diameter}")

     def produce_shade(self):
          print(f"[asking the {self.name} to produce shade]")
          print(f"Tree {self.name} now produces a shade of {self._height}cm long and {self.diameter}cm wide.")
class Vegetable(Plant):
     def __init__(self, name : str,height : float,age : int ,harvest_season : str,nutritional_value : str):
          super().__init__(name, height, age)
          self.harvest_season = harvest_season
          self.nutritional_value = nutritional_value
     def age(self):
          super().age()
          self.nutritional_value += 0.5
     def grow(self):
          super().grow()
          self.nutritional_value += 0.5
     def show(self):
          super().show()
          print(f"Harvest season : {self.harvest_season}")
          print(f"Nutritional value {self.nutritional_value}")


if __name__ == "__main__":
     print("=== Garden Plant Types ===")
     print("=== Flower")
     Rose = Flower("Rose" , 15 , 10 , "Red")
     Rose.show()
     Rose.bloom()

     print("===Tree")
     Oak = Tree("Oak" , 200 , 365 , 5)
     Oak.show()
     Oak.produce_shade()
     print("===Vegetable")
     Tomato = Vegetable("Tomato", 5, 10, "April", 0)
     Tomato.show()
     print("[make tomato grow and age for 20 days]")
     for i in range(20):
          Tomato.grow()
          Tomato.age()
     Tomato.show()
     
