#!/usr/bin/env python3
class Plant:
    def show(self) -> None :
        print(f"{self.name}: {self.height}cm, {self.age} days old ")


if __name__ == "__main__" :
    print("=== Garden Plant Registry ===")
    rose = Plant()
    rose.name = "Rose"
    rose.height = 25
    rose.age = 30
    SunFlower = Plant()
    SunFlower.name = "SunFlower"
    SunFlower.height = 80
    SunFlower.age = 45
    Cactus = Plant()
    Cactus.name = "Cactus"
    Cactus.height = 15
    Cactus.age = 120
    for Plant in (rose, SunFlower, Cactus) :
        Plant.show()

