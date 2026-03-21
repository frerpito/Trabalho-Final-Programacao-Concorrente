# constants.py
# Constants for cell types, map, colors, and configuration

import pygame

# --- Grid Configuration ---
GRID_WIDTH = 26
GRID_HEIGHT = 13
CELL_SIZE = 40

# --- Window Configuration ---
WINDOW_WIDTH = GRID_WIDTH * CELL_SIZE
WINDOW_HEIGHT = GRID_HEIGHT * CELL_SIZE
FPS = 60

# --- Colors ---
COLOR_BG = (255, 255, 255)
COLOR_ROAD_1 = (190, 190, 190)
COLOR_ROAD1 = (211, 211, 211)
COLOR_ROAD = (200, 200, 200)
COLOR_INTERSECTION = (255, 165, 0) # Orange
COLOR_BUILDING = (100, 100, 100)
COLOR_CAR_FAST = (255, 0, 0)   # Red
COLOR_CAR_MED = (255, 255, 0)  # Yellow
COLOR_CAR_SLOW = (0, 255, 0)   # Green
COLOR_AMBULANCE = (0, 0, 255)  # Blue

COLOR_LIGHT_RED = (200, 0, 0)
COLOR_LIGHT_GREEN = (0, 200, 0)

# --- Directions Mapping ---
# 0 = Building
# 'D' = Down, 'U' = Up, 'R' = Right, 'L' = Left
# 'DR' = Down & Right (Intersection)
# 'DL' = Down & Left (Intersection)
# 'UR' = Up & Right (Intersection)
# 'UL' = Up & Left (Intersection)
#
# Intersections happen where roads cross. We map them explicitly based on the image:
# Horizontal roads: Rows 3 (R), 4 (L), 8 (R), 9 (L)
# Vertical roads: 
# Cols 3 (D), 4 (U)
# Cols 9 (D), 10 (D)
# Cols 15 (U), 16 (U)
# Cols 21 (D), 22 (U)

def build_map():
    grid = [['0' for _ in range(GRID_WIDTH)] for _ in range(GRID_HEIGHT)]
    
    # Fill horizontal roads
    for r in (3, 8):
        for c in range(GRID_WIDTH):
            grid[r][c] = 'R'
    for r in (4, 9):
        for c in range(GRID_WIDTH):
            grid[r][c] = 'L'
            
    # Fill vertical roads and intersections
    v_cols = {
        3: 'D', 4: 'U',
        9: 'D', 10: 'D',
        15: 'U', 16: 'U',
        21: 'D', 22: 'U'
    }
    
    for c, v_dir in v_cols.items():
        for r in range(GRID_HEIGHT):
            if grid[r][c] == '0':
                grid[r][c] = v_dir
            else:
                h_dir = grid[r][c]
                # It is an intersection. Store both allowed directions (car maintains its own direction)
                grid[r][c] = f"{v_dir}{h_dir}"
                
    return grid

MAP_GRID = build_map()

# Map direction string to (dx, dy)
DIR_OFFSETS = {
    'R': (1, 0),
    'L': (-1, 0),
    'U': (0, -1),
    'D': (0, 1)
}

# Starting positions for cars going in specific directions
# R -> spawns at col 0, row 3 or 8
# L -> spawns at col 25, row 4 or 9
# D -> spawns at row 0, col 3, 9, 10, 21
# U -> spawns at row 12, col 4, 15, 16, 22
SPAWN_POINTS = [
    # (x, y, dir_str)
    (0, 3, 'R'), (0, 8, 'R'),
    (25, 4, 'L'), (25, 9, 'L'),
    (3, 0, 'D'), (9, 0, 'D'), (10, 0, 'D'), (21, 0, 'D'),
    (4, 12, 'U'), (15, 12, 'U'), (16, 12, 'U'), (22, 12, 'U')
]

# Ticking configurations
# The clock ticks every CLOCK_TICK_MS milliseconds. Let's make it 200ms per tick for visual clarity.
CLOCK_TICK_MS = 200

# Speeds = number of ticks required to move 1 cell
# "Carro rapido se movimenta em 1 tick, medio em 2 ticks, lento em 4 ticks"
SPEEDS = {
    'FAST': 1,
    'MEDIUM': 2,
    'SLOW': 4
}

# Probability configurations
MAX_CARS = 20
MIN_CARS = 10
