#!/usr/bin/env python3
class Plant : 
    def __init__ (self, name : str, height : float, age : int) :
        self.name = name
        self.height = height
        self.age = age

    def show(self) -> None :
            print(f" Created : {self.name}: {self.height:.1f}cm, {self.age} days old ")


if __name__ == "__main__" :
    rose = Plant("Rose" , 25, 30)
    Oak = Plant("Oak" , 200 , 365)
    Cactus = Plant("Cactus" , 5 , 90)
    SunFlower = Plant("SunFlower" , 80 , 45)
    Fern = Plant("Fern" , 15 , 120)
    print("=== Plant Factory Output ===")
    for Plant in (rose, Oak, Cactus, SunFlower, Fern) :
        Plant.show()


