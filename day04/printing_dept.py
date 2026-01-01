def accessible_rolls_in_grid(grid, max_neighbors, remove_rolls = False, num_accessible_rolls = 0) :
  """
  Return number of accessible rolls of paper in a grid

  Parameters
  ----------
  grid : array
    a grid of slots with or without rolls of paper

  max_rolls : int
    max number of rolls around a roll so it is still accessible

  remove_rolls : bool
    if true, remove rolls if accessible and recall function until no rolls are accessible

  num_accessible_rolls : int
    number of accessible rolls counted so far
  """
  modified_grid = grid.copy()
  is_grid_modified = False

  for i in range(len(modified_grid)) :
    for j in range(len(modified_grid[i])) :
      # if it's a roll of paper
      if modified_grid[i][j] == "@" :
        # get intervals endpoints for j to check around current roll
        infimum = 0
        supremum = len(modified_grid[i]) - 1
        if j-1 > 0 :
          infimum = j-1
        if j+1 < len(modified_grid[i]) - 1 :
          supremum = j+1
        
        # check on the same row, -1 so we don't count current roll
        num_rolls_around = modified_grid[i][infimum:supremum+1].count("@") - 1
        # check rolls on row above
        if i-1 >= 0 :
          num_rolls_around += modified_grid[i-1][infimum:supremum+1].count("@")
        # check rolls on row beneath
        if i+1 <= len(modified_grid)-1 :
          num_rolls_around += modified_grid[i+1][infimum:supremum+1].count("@")
        
        # if there roll is accessible
        if num_rolls_around <= max_neighbors :
          num_accessible_rolls += 1
          if remove_rolls : # remove the roll
            modified_grid[i] = modified_grid[i][0:j] + "x"
            if j != len(grid[i]) - 1 :
              modified_grid[i] += grid[i][j+1:len(grid[i])]
          is_grid_modified = True
  
  # if rolls has been removed
  if is_grid_modified and remove_rolls :
    return accessible_rolls_in_grid(modified_grid, max_neighbors, remove_rolls, num_accessible_rolls)
  else :
    return num_accessible_rolls


def parseInput(file):
  with open(file, 'r') as f:
    inputArr = f.read().split('\n')
  return inputArr

##################################################

grid = parseInput("printing_dept.txt")

num_accessible_rolls = accessible_rolls_in_grid(grid, 3)
num_accessible_rolls_with_remove = accessible_rolls_in_grid(grid, 3, True)

print(f"Total accessible rolls = {num_accessible_rolls}") # 1626
print(f"Total accessible rolls with remove = {num_accessible_rolls_with_remove}") # 9173