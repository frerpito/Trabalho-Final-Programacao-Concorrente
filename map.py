import threading
from constants import GRID_WIDTH, GRID_HEIGHT, MAP_GRID, DIR_OFFSETS

class Grid:
    def __init__(self):
        # Um mutex por célula
        self.locks = [[threading.Lock() for _ in range(GRID_WIDTH)] for _ in range(GRID_HEIGHT)]
        
        # Keep track of what car is in what cell for visualization and debugging
        self.cars = []
        self.cars_lock = threading.Lock() # To protect the list of cars
        
    def add_car(self, car):
        with self.cars_lock:
            self.cars.append(car)
            
    def remove_car(self, car):
        with self.cars_lock:
            if car in self.cars:
                self.cars.remove(car)

    def is_valid_pos(self, x, y):
        return 0 <= x < GRID_WIDTH and 0 <= y < GRID_HEIGHT
        
    def acquire(self, x, y):
        if self.is_valid_pos(x, y):
            self.locks[y][x].acquire()
            
    def release(self, x, y):
        if self.is_valid_pos(x, y):
            self.locks[y][x].release()

    def get_next_pos(self, x, y, direction):
        dx, dy = DIR_OFFSETS[direction]
        return x + dx, y + dy
