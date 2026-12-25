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

if __name__ == "__main__":
    print("=== Garden Security System ===")
    rose = Plant("Rose", 15, 10)
    rose.show()
    print("")
    rose.set_height(25)
    rose.set_age(30)
    print("")
    rose.set_height(-10)
    rose.set_age(-20)
    print(f"Current state : {rose.name} : {rose.get_height():.1f}cm , {rose.get_age()} days old")

            
 

   

