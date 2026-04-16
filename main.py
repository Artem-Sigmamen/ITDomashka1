import random

class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age
        self.avg_mark = random.randint(8, 12)
        self.gladness = 50
        self.progress = 0
        self.money = 50
        self.alive = True

    def __str__(self):
        return f"Name: {self.name}, Age: {self.age}, Mark: {self.avg_mark}"

    def to_study(self):
        print("Time to study")
        self.progress += 1
        self.gladness -= 5

    def to_sleep(self):
        print("Time to sleep")
        self.gladness += 3

    def to_chill(self):
        print("Time to chill")
        self.gladness += 5
        self.progress -= 0.5
        self.money -= 10

    def to_work(self):
        print("Time to work")
        self.money += 20
        self.gladness -= 3

    def end_of_day(self):
        print(f"Progress: {self.progress:.2f}")
        print(f"Gladness: {self.gladness:.2f}")
        print(f"Money: {self.money}")

    def is_alive(self):
        if self.gladness <= 0:
            print("Depression... Game over")
            self.alive = False
        elif self.progress < -5:
            print("Expelled...")
            self.alive = False
        elif self.money <= -50:
            print("Bankrupt...")
            self.alive = False

    def live(self, day):
        print(f"Day {day} of {self.name}")

        if self.money < 20:
            self.to_work()
        elif self.progress < 5:
            self.to_study()
        elif self.gladness < 20:
            self.to_sleep()
        else:
            self.to_chill()

        self.end_of_day()
        self.is_alive()


nick = Student("Nick", 20)

for day in range(1, 366):
    if not nick.alive:
        break
    nick.live(day)