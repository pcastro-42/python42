class Plant:
    def __init__(self, name: str, height: float, age: int, rate: float = 1.0):
        self.name = name
        self.height = height
        self.age_days = age
        self.rate = rate

    def show(self):
        print(f"{self.name}: {self.height:.1f}cm, {self.age_days} days old")

    def age(self, days: int):
        self.age_days += days

    def grow(self):
        self.height += self.rate
        self.rate *= 0.9


if __name__ == "__main__":
    rose = Plant("Rose", 25, 25)
    sunflower = Plant("Sunflower", 80, 45)
    cactus = Plant("Cactus", 15, 120)

    height_initial = rose.height
    print("=== Garden Plant Growth ===")
    rose.show()
    for day in range(7):
        print(f"=== Day {day} ===")
        rose.age(1)
        rose.grow()
        rose.show()
    height_final = rose.height
    print(f"Growth this week: {(height_final - height_initial):.1f}")
