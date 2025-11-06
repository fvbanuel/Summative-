import random
def create_grid(width:int, height:int) -> list[list[str]]:
    """Creates a rectangular grid with width and height at least 5. 

    Args: 
        width(int): The number columns in the grid, greater than or equal to 5
        height(int) : The number of rows in the grid, greater than 
            or equal to 5
    
    Returns:
        list[list[str]]: A 2D list representing the grid initialised to '.'
            characters.

    Raises:
        ValueError: If the indexes don't run from at least the range 0 to 5,
            i.e., if width < 5 or height < 5. 

    """
    if width < 5 or height < 5:
        raise ValueError("Width and height must be at least 5.")

    grid = [['.' for _ in range(width)] for _ in range(height)]
    return grid


def add_animal(grid: list[list[str]], x:int, y:int, species:str) -> bool:
    """ Add an animal(fox or rabbit) to the grid at position (x,y)
    
    In the documentation, the coordinates (x,y) always refer to
    the Cartesian coordinates on the grid as opposed to the row-column index.

    Args:
        grid (list[list[str]]): The grid to add the animal to.
        x (int): The x-coordinate (column index) to place the animal.
        y (int): The y-coordinate (row index) to place the animal.
        species (str): The species of the animal, either 
            'F' for fox or 'R' for rabbit.

    Returns:
        bool: True if the animal was added successfully, False otherwise.
        
    Raises:
        ValueError: The species is invalid( not 'F' or 'R') 
            or the input coordinates (x,y) are out of bounds.
    """
    if species not in ('F', 'R'):
        raise ValueError("Species must be 'F' for fox or 'R' for rabbit.")
    
    height = len(grid)
    width = len(grid[0])

    if (x < 0 or x >= width) or (y < 0 or y >= height):
        raise ValueError("Coordinates (x,y) are out of bounds.")

    if grid[y][x] == '.':
        grid[y][x] = species
        return True
    else:
        return False


def move_animal(grid:list[list[str]],x1:int,y1:int,x2:int,y2:int) -> bool:
    """Move animal in the grid from position (x1,y1) to (x2,y2) if valid move.

    Moves an animal from one cell to another if the destination is valid.
    Rules: (1) An animal can only move one cell at a time (up,down ,left,right)
    (2) Rabbits ('R') can only move to empty cells ('.')
    (3) Foxes ('F') can move to empty cells ('.') or cells occupied by 
    rabbits ('R'), in which case the rabbit is 'eaten' and removed
    from the grid. 


    Args:
        grid (list[list[str]]): The grid containing the animals.
        x1 (int): The x-coordinate of the animal to move.
        y1 (int): The y-coordinate of the animal to move.
        x2 (int): The x-coordinate of the destination cell.
        y2 (int): The y-coordinate  of the destination cell.

    Returns:
        bool: True if the move was successful(empty cell '.' or rabbit eaten)
            False if the move is out of bounds or the destination is occupied 
            by the same species.

    """
    height = len(grid)
    width = len(grid[0])

    # Check if source and destination are within bounds
    if ((x1 < 0 or x1 >= width) or (y1 < 0 or y1 >= height) or
        (x2 < 0 or x2 >= width) or (y2 < 0 or y2 >= height)):
        return False

    # Check if the move is only one cell away
    if abs(x2 - x1) + abs(y2 - y1) != 1:
        return False

    animal = grid[y1][x1]
    destination = grid[y2][x2]

    if animal == 'R':
        # Rabbits can only move to empty cells
        if destination == '.':
            grid[y2][x2] = 'R'
            grid[y1][x1] = '.'
            return True
        else:
            return False
    elif animal == 'F':
        # Foxes can move to empty cells or eat rabbits
        if destination == '.' or destination == 'R':
            grid[y2][x2] = 'F'
            grid[y1][x1] = '.'
            return True
        else:
            return False
    else:
        # No animal at the source position
        return False
    


def simulate_step(grid:list[list[str]]) -> int:
    """Performs one simulation step and updates the grid accordingly.

    Simulates one time step by randomly moving the animal. Rabbits and 
    foxes must move to an adjacent empty cell randomly. 

    Args:
        grid(list[list[str]]): The grid where the simulation is executed
    Returns:
        int: The number of rabbits remaining on the grid after the step

    """

    

    height = len(grid)
    width = len(grid[0])
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]  # left, right, up, down

    # Create a copy of the grid to track moves
    new_grid = [row[:] for row in grid]

    for y in range(height):
        for x in range(width):
            animal = grid[y][x]
            if animal in ('R', 'F'):
                step = random.choice(directions) #Random direction to move to 
                moved = False
                dx, dy = step
                new_x, new_y = x + dx, y + dy
                if move_animal(new_grid, x, y, new_x, new_y):
                    moved = True

                

    # Update the original grid
    for y in range(height):
        for x in range(width):
            grid[y][x] = new_grid[y][x]

    # Count remaining rabbits after the simulation step
    rabbit_count = sum(row.count('R') for row in grid)
    return rabbit_count

def _count_rabbits_recursive(grid:list[list[str]],x:int,y:int) -> int:
    """Helper function for counting rabbits recursively by rows.

    Args:
        grid (list[list[str]]): The grid to count rabbits in.
        x (int): The current x-coordinate (column).
        y (int): The current y-coordinate (row).

    Returns:
        int: The number of rabbits in the grid from (x, y) .
    """
    #Base case 1: check if end of grid reached
    if y >= len(grid):
        return 0
    #Base case 2: if end of row reached, move to next row 
    if x >= len(grid[0]):
        return _count_rabbits_recursive(grid, 0, y + 1)

    #count rabbit at current position if present and move to next entry in row
    if grid[y][x] == 'R':
        count = 1
    else:
        count = 0
    return count + _count_rabbits_recursive(grid, x + 1, y)


def count_rabbits(grid:list[list[str]]) -> int:
    """Invokes recursive function to count rabbits in the grid.

    Args:
        grid (list[list[str]]): The grid to count rabbits in.

    Returns:
        int: The number of rabbits in the grid.
    """

    return _count_rabbits_recursive(grid, 0, 0)

def summary(grid:list[list[str]]) -> tuple[int,int]:
    """Returns a tuple indicating the number of foxes and rabbits in the grid.

    Args:
        grid (list[list[str]]): The grid to summarize.
    
    Returns:
        tuple[int,int]: A tuple (fox_count, rabbit_count) representing the 
            number of foxes and rabbits in the grid.
    
    
    
    """
    # count foxes iteratively row by row
    fox_count = sum(row.count('F') for row in grid)
    # count rabbits using the recursive function
    rabbit_count = count_rabbits(grid)

    return fox_count, rabbit_count




