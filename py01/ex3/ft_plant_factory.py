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
    oak = Plant("Oak", 200, 365)
    cactus = Plant("Cactus", 5, 90)
    sunflower = Plant("Sunflower", 80, 45)
    fern = Plant("Fern", 15, 120)

    lst = [rose, oak, cactus, sunflower, fern]
    print("=== Plant Factory Output ===")
    for plant in lst:
        print("Created: ", end='')
        plant.show()
