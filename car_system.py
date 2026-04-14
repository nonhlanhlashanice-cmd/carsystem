class Car:
    def __init__(self, name, color):
        self.name = name
        self.color = color
        self.engine_on = False

    def start_engine(self):
        self.engine_on = True
        print("Engine on")

    def drive(self):
        if self.engine_on:
            print(self.color, self.name, "is driving")
        else:
            print("Start the engine first!")

    def stop(self):
        print(self.name, "has stopped")

    def turn_off_engine(self):
        self.engine_on = False
        print("Engine off")


car1 = Car("Toyota", "Red")

car1.start_engine()
car1.drive()
car1.stop()
car1.turn_off_engine()
   