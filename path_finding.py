#We have got the entire A* algorithm as the pathfinding module is not working with latest pip releases
import math
import tkinter as tk  # <-- Import the graphics library

# --- 1. The A* Helper Functions ---

def heuristic(a, b):
    (x1, y1) = a
    (x2, y2) = b
    return abs(x1 - x2) + abs(y1 - y2)

def reconstruct_path(came_from, current):
    total_path = [current]
    while current in came_from:
        current = came_from[current]
        total_path.append(current)
    return total_path[::-1] # Reverse the path to get start -> end

# --- 2. The A* Pathfinding Function (Same as before) ---

def find_path_a_star(grid, start, end):
    height = len(grid)
    width = len(grid[0])
    
    open_list = [start]
    closed_set = set()
    came_from = {}
    
    g_score = { (x,y): float('inf') for y in range(height) for x in range(width) }
    g_score[start] = 0
    
    f_score = { (x,y): float('inf') for y in range(height) for x in range(width) }
    f_score[start] = heuristic(start, end)
    
    while open_list:
        current = None
        current_f_score = float('inf')
        for node in open_list:
            if f_score[node] < current_f_score:
                current_f_score = f_score[node]
                current = node
        
        if current is None:
            return None

        if current == end:
            return reconstruct_path(came_from, current)
        
        open_list.remove(current)
        closed_set.add(current)
        
        (x, y) = current
        for dx, dy in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
            neighbor = (x + dx, y + dy)
            
            if not (0 <= neighbor[0] < width and 0 <= neighbor[1] < height):
                continue
            if grid[neighbor[1]][neighbor[0]] == 1:
                continue
            if neighbor in closed_set:
                continue
            
            tentative_g_score = g_score[current] + 1
            
            if tentative_g_score < g_score[neighbor]:
                came_from[neighbor] = current
                g_score[neighbor] = tentative_g_score
                f_score[neighbor] = tentative_g_score + heuristic(neighbor, end)
                
                if neighbor not in open_list:
                    open_list.append(neighbor)
    return None

# --- 3. The Graphics Drawing Function ---

def draw_visual_grid(grid, path, start, end):
    
    TILE_SIZE = 40  # Size of each square in pixels
    
    height = len(grid)
    width = len(grid[0])
    
    window_height = height * TILE_SIZE
    window_width = width * TILE_SIZE
    
    window = tk.Tk()
    window.title("A* Pathfinding Visualization")
    
    canvas = tk.Canvas(window, width=window_width, height=window_height)
    canvas.pack()
    
    # Loop through every tile in the grid
    for y in range(height):
        for x in range(width):
            
            color = "white" # Default for empty path
            
            if (x, y) == start:
                color = "green"
            elif (x, y) == end:
                color = "red"
            elif path and (x, y) in path:
                color = "lightblue"
            elif grid[y][x] == 1:
                color = "black"
                
            x1 = x * TILE_SIZE
            y1 = y * TILE_SIZE
            x2 = x1 + TILE_SIZE
            y2 = y1 + TILE_SIZE
            
            canvas.create_rectangle(x1, y1, x2, y2, fill=color, outline="gray")
    
    window.mainloop()

# --- 4. Main Part of the Script ---

# 1 = Obstacle (shelf/wall)
# 0 = Walkable Path
matrix = [
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 1, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 1, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 1, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 1, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 1, 0, 1, 1, 1, 1, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
]

# Define start and end points (x, y)
start_point = (0, 0)
end_point = (9, 9)

# Run the A* algorithm
path = find_path_a_star(matrix, start_point, end_point)

# --- Check for path and draw ---
if path:
    print(f"Path found! It takes {len(path) - 1} steps.")
    print("Opening graphics window...")
    # This will open the new window
    draw_visual_grid(matrix, path, start_point, end_point)
else:
    print(f"No path found from {start_point} to {end_point}!")


''' ---- if pathfinding module worked : 

#AUTOMATING THE PATH FINDING FUNCTION OF AN AGV

from pathfinding.core.grid import Grid

from pathfinding.finder.a_star import AStarFinder





matrix = [

    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],

    [0, 0, 0, 1, 0, 0, 0, 0, 0, 0],  # Obstacle at (3, 1)

    [0, 0, 0, 1, 0, 0, 0, 0, 0, 0],  # Obstacle at (3, 2)

    [0, 0, 0, 1, 0, 0, 0, 0, 0, 0],  # Obstacle at (3, 3)

    [0, 0, 0, 1, 0, 0, 0, 0, 0, 0],  # Obstacle at (3, 4)

    [0, 0, 0, 1, 0, 1, 1, 1, 1, 0],  #this grid can be changed manually by the user where "1" represents wall

    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],

    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],

    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],

    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0]

]



grid = Grid(matrix=matrix)



start = grid.node(0, 0)

end = grid.node(9, 7)



finder = AStarFinder()

path, runs = finder.find_path(start, end, grid)





if path:

    print(f"Path found! It takes {len(path) - 1} steps.")

    print("Path coordinates:")

    print(path)

   

    print("\nVisual Grid: The Chosen Path")

    for y in range(len(matrix)):

        for x in range(len(matrix[0])):

            if (x, y) == start.pos:

                print('S', end=' ')

            elif (x, y) == end.pos:

                print('E', end=' ')

            elif (x, y) in path:

                print('•', end=' ')

            elif matrix[y][x] == 1:

                print('#', end=' ')

            else:

                print('.', end=' ')

        print()

else:

    print("No path found!")
'''