#!/usr/bin/env python3
class Plant : 
    def show(self) -> None :
         print(f"{self.name}: {self.height:.1f}cm, {self.age_day} days old ")
    def age(self) -> None :
         self.age_day += 1
    def grow(self) -> None :
         self.height = self.height + 0.8

if __name__ == "__main__" :
    print("=== Garden Plant Growth ===")
    rose = Plant()
    rose.name = "Rose"
    rose.height = 25
    rose.age_day = 30
    rose.show()
    for i in range(1,8) :
         print(f"=== Day {i} ===")
         rose.age()
         rose.grow()
         rose.show()
print("Growth this week : 5.6cm")
        