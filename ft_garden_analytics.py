#!/usr/bin/env python3


class Plant:
    class statistics:
        def __init__(self) -> None:
            self.age_count = 0
            self.show_count = 0
            self.grow_count = 0

        def increase_age_count(self, value: int = 1) -> None:
            self.age_count += value

        def increase_grow_count(self, value: int = 1) -> None:
            self.grow_count += value

        def increase_show_count(self, value: int = 1) -> None:
            self.show_count += value

    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name
        if height < 0:
            print("height can't be negative")
            self._height: float = 0
        else:
            self._height = height
        if age < 0:
            print("age can't be negative")
            self._age: int = 0
        else:
            self._age = age
        self.plant_counter = self.statistics()

    def age(self) -> None:
        self._age += 1
        self.plant_counter.increase_age_count(1)

    def grow(self) -> None:
        self._height = self._height + 2.1
        self.plant_counter.increase_grow_count(1)

    def show(self) -> None:
        print(f"{self.name}: {self._height:.1f}cm, {self._age} days old ")
        self.plant_counter.increase_show_count(1)

    def show_status(self) -> None:
        print(f"[statictics for {self.name}]")
        print(
            f"status: {self.plant_counter.grow_count} grow, "
            f"{self.plant_counter.age_count} age, "
            f"{self.plant_counter.show_count} show"
        )

    @staticmethod
    def is_more_than_year(value: int) -> bool:
        if value > 365:
            return True
        return False

    @classmethod
    def anonymous(cls) -> "Plant":
        return cls("unkown plant", 0, 0)

    def set_height(self, value: float) -> None:
        if value < 0:
            print(f"{self.name} : Error, height can't be negative")
            print("Height update rejected")
        else:
            self._height = value
            print(f"Height updated : {self._height:.1f}cm")

    def set_age(self, value: int) -> None:
        if value < 0:
            print(f"{self.name} : Error, age can't be negative")
            print("age update rejected")
        else:
            self._age = value
            print(f"age updated : {self._age} days old")

    def get_height(self) -> float:
        return self._height

    def get_age(self) -> int:
        return self._age

def display_plant_statistics(plant: Plant) -> None:
    plant.show_status()

class Flower(Plant):
    def __init__(self, name: str, height: float, age: int, color: str) -> None:
        super().__init__(name, height, age)
        self.color = color
        self.bloom_status = False

    def show(self) -> None:
        super().show()
        print(f"Color : {self.color}")
        self.is_bloom()

    def bloom(self) -> None:
        self.bloom_status = True

    def is_bloom(self) -> None:
        if self.bloom_status:
            print(f"{self.name} is blooming beautifully!")
        else:
            print(f"{self.name} has not bloomed yet")

    def show_status(self) -> None:
        super().show_status()


class Seeds(Flower):
    def __init__(
        self, name: str, height: float, age: int, color: str, seeds_num: int
    ) -> None:
        super().__init__(name, height, age, color)
        self.seeds_num = seeds_num

    def show(self) -> None:
        super().show()
        print(f"Seeds {self.seeds_num}")
    
    def show_status(self) -> None:
        super().show_status()

    def bloom(self) -> None:
        super().bloom()
        self.seeds_num += 42


class Tree(Plant):
    def __init__(
        self, name: str, height: float, age: int, diameter: float
    ) -> None:
        super().__init__(name, height, age)
        self.diameter = diameter
        self.shades_count = 0

    def show(self) -> None:
        super().show()
        print(f"{self.name} diameter : {self.diameter}")

    def produce_shade(self) -> None:
        print(f"[asking the {self.name} to produce shade]")
        print(
            f"Tree {self.name} now produces a shade of "
            f"{self._height:.1f}cm long and {self.diameter:.1f}cm wide."
        )
        self.shades_count += 1

    def show_status(self) -> None:
        super().show_status()
        print(f"{self.shades_count} shades")


class Vegetable(Plant):
    def __init__(
        self,
        name: str,
        height: float,
        age: int,
        harvest_season: str,
        nutritional_value: float,
    ) -> None:
        super().__init__(name, height, age)
        self.harvest_season = harvest_season
        self.nutritional_value = nutritional_value

    def age(self) -> None:
        super().age()
        self.nutritional_value += 0.5

    def grow(self) -> None:
        super().grow()
        self.nutritional_value += 0.5

    def show(self) -> None:
        super().show()
        print(f"Harvest season : {self.harvest_season}")
        print(f"Nutritional value {self.nutritional_value}")

    def show_status(self) -> None:
        super().show_status()


if __name__ == "__main__":
    print("=== Garden statistics ===")
    print("=== Check year-old")
    print(f"is 30 days more than a year? -> {Plant.is_more_than_year(30)}")
    print(f"is 400 days more than a year? -> {Plant.is_more_than_year(400)}")
    print("=== Flower")
    Rose = Flower("Rose", 15, 10, "red")
    Rose.show()
    Rose.show_status()
    print(f"[asking the Rose to bloom and grow]")
    Rose.grow()
    Rose.bloom()
    Rose.show()
    Rose.show_status()
    print("=== Tree")
    Oak = Tree("Oak", 200, 365, 5)
    Oak.show()
    Oak.show_status()
    Oak.produce_shade()
    Oak.show_status()
    print("=== Seed")
    sunFlower = Seeds("SunFlower", 80, 45, "Yellow", 0)
    sunFlower.show()
    print("[make sunflower grow, age and bloom]")
    sunFlower.age()
    sunFlower.bloom()
    sunFlower.grow()
    sunFlower.show()
    sunFlower.show_status()
    print("=== Anonymous")
    ano = Plant.anonymous()
    ano.show()
    ano.show_status()

