"""
Solve up to Hard sudoku. All the examples below are hard ones, which are tested and passed
Except for the current example is Evil hard and not solved yet
Programmed in 2 whole days, 18/2/2023
Also a message for me in the future: have you got the dream job yet?
Note: not finished since the Evil difficulty is not solved. Some idea to improve the program is in DualElim Func
"""

import copy  # used to deep copy a list (so when we make changes to the original and the deep copy is unaffacted)


def initBoard(puzzle):
  '''If its a start number, add to a list to be analized. 
  If empty slots, add list of all possible numbers to that slot (these will be called as 'ghost numbers'
  '''
  new_num = []
  for row in range(9):
    for col in range(9):
      if puzzle[row][col] == 0:
        puzzle[row][col] = [1, 2, 3, 4, 5, 6, 7, 8, 9]
      else:
        new_num.append((row, col, puzzle[row][col]))
  return puzzle, new_num

def linealElim(puzzle, new_num):
  """This is basic elimination of ghosts: when we found new number, all ghosts of that number in same row, collumn or block will be removed."""
  for r, c, x in new_num:
    puzzle = clearCol(puzzle, x, c)
    puzzle = clearRow(puzzle, x, r)
    puzzle = clearBlock(puzzle, x, r, c)
  return puzzle

def clearRow(puzzle, num, row):
  '''helper for LinealElim, clear all ghosts of a number in that number's row'''
  for col in range(9):
    if isinstance(puzzle[row][col], list) and (num in puzzle[row][col]):
      puzzle[row][col].remove(num)
  return puzzle

def clearCol(puzzle, num, col):
  '''helper for LinealElim, clear all ghosts of a number in that number's col'''
  for row in range(9):
    if isinstance(puzzle[row][col], list) and num in puzzle[row][col]:
      puzzle[row][col].remove(num)
  return puzzle

def clearBlock(puzzle, x, r, c):
  '''helper for LinealElim, clear all ghosts of a number in that number's block'''
  r_start = (r // 3) * 3
  c_start = (c // 3) * 3
  for row in range(r_start, r_start + 3):
    for col in range(c_start, c_start + 3):
      if isinstance(puzzle[row][col], list) and x in puzzle[row][col]:
        puzzle[row][col].remove(x)
  return puzzle

def printer(puzzle):
  '''print the sudoku board and the number of unsolved slots'''
  res = ''
  left = 0
  for row in range(9):
    for col in range(9):
      if isinstance(puzzle[row][col], list):
        res += '- '
        left += 1
      else:
        res += str(puzzle[row][col]) + ' '
      if col % 3 == 2:
        res += '|'
    res += '\n'
    if row % 3 == 2:
      res += '______________________\n'
  res += '\n\n'
  print(f'there are stil {left} numbers left')
  print(res)

def searchNewNum(puzzle):
  '''After some ghosts are eliminated, this func checks if theres any new obvious numbers through 2 searches:
      1 Check if a slot has exactly 1 ghost  (if yes then exit with lists of all new numbers)
      2 Check if a number that only has 1 ghost in the whole area (col, row, block)
     Both searchs update the board if new numbers are found, and return a list of all newly added numbers.
     3 ghost lists are also returned so Elim functions can use them to eliminate more ghosts
  '''
  new_num = set()
  # Show all current ghosts on board in 3 different style. Each list has 9 dictionaries representing 9 areas (rows/collumns/blocks)
  # Each dictionary has all the numbers that is still missing in that area, together with their possible locations
  # For list Rows, the index of the dictionary represent the row, so only the col location needs to be saved, same apply for list Cols
  #   but for list Squares, both row and col need to be saved
  ghost_rows = [{}, {}, {}, {}, {}, {}, {}, {}, {}]     # [ {num1: [col1, col2], num2: [col1, ...]}, {#row2}, {#row3}, ... ]
  ghost_cols = [{}, {}, {}, {}, {}, {}, {}, {}, {}]     # [ {num1: [row1, row2], num2: [row1, ...]}, {#col2}, {#col3}, ... ]
  ghost_squrs = [{}, {}, {}, {}, {}, {}, {}, {}, {}]    # [ {num1: [(row1, col1), (row2, col2)], num2: [(row1, col1), ...]}, {#block2}, ... ]
  ghost_gang = [ghost_rows, ghost_cols, ghost_squrs]

  # Search 1
  for row in range(9):
    for col in range(9):
      if isinstance(puzzle[row][col], list) and len(puzzle[row][col]) == 1:
        puzzle[row][col] = puzzle[row][col][0]
        new_num.add((row, col, puzzle[row][col]))
  if len(new_num):
    return puzzle, list(new_num), ghost_gang

  # Search 2 (only happens if search 1 found nothing)
      # Update the 3 ghost lists
  for row in range(9):
    for col in range(9):
      if isinstance(puzzle[row][col], list):
        for num in puzzle[row][col]:
          if num not in ghost_rows[row]:  # update Rows list
            ghost_rows[row][num] = []
          ghost_rows[row][num].append(col)
          if num not in ghost_cols[col]:   # update Cols list
            ghost_cols[col][num] = []
          ghost_cols[col][num].append(row)
          squr_i = (col//3) + 3 * (row//3)  # calculate index for ghost square list based on coord
          if num not in ghost_squrs[squr_i]:   # update Squares list
            ghost_squrs[squr_i][num] = []
          ghost_squrs[squr_i][num].append((row, col))

      # search new num using the 3 ghost lists
  for i, r in enumerate(ghost_rows):
    for num in r:
      if len(r[num]) == 1:
        row, col = i, r[num][0]
        puzzle[row][col] = num
        new_num.add((row, col, num))
  for i, c in enumerate(ghost_cols):
    for num in c:
      if len(c[num]) == 1:
        row, col = c[num][0], i
        puzzle[row][col] = num
        new_num.add((row, col, num))
  for i, s in enumerate(ghost_squrs):
    for num in s:
      if len(s[num]) == 1:
        row, col = s[num][0][0], s[num][0][1]
        puzzle[row][col] = num
        new_num.add((row, col, num))
  return puzzle, list(new_num), ghost_gang

def ghostElim(puzzle, ghost_squrs):
  """Same elimination method like LinealElim, but use ghosts instead of numbers:
     if number has ghosts inside a block on the same row/col, then remove other ghosts of this num in that row/col
     Directly remove the ghosts from the board, and also return a signal whether if the board is modified"""
  change = False
  for s in ghost_squrs:
    ghost_dict = {}  # keep tracks of how many unique rows/col a number's ghosts cover
    for num in s:
      if num not in ghost_dict:
        ghost_dict[num] = [set(), set()]
      for row, col in s[num]:
        ghost_dict[num][0].add(row)
        ghost_dict[num][1].add(col)
    # Check if a number has all ghosts on the same row/col, if yes then update the board and the change signal
    for num in ghost_dict:
      if len(ghost_dict[num][0]) == 1:
        row = list(ghost_dict[num][0])[0]
        for col in range(9):
          if col in ghost_dict[num][1]:
            continue
          if isinstance(puzzle[row][col], list) and (num in puzzle[row][col]):
            puzzle[row][col].remove(num)
            change = True
      if len(ghost_dict[num][1]) == 1:
        col = list(ghost_dict[num][1])[0]
        for row in range(9):
          if row in ghost_dict[num][0]:
            continue
          if isinstance(puzzle[row][col], list) and (num in puzzle[row][col]):
            puzzle[row][col].remove(num)
            change = True
  return puzzle, change

def dualElim(puzzle, ghost_gang):
  """Eliminate ghosts based on 2 similar but different methods:
   Method 1: if 2 numbers can only be in the same 2 slots then no other numbers can also be in these 2 slots
   Method 2: if 2 slots have only 2 possible numbers, then all ghosts of these numbers in other slots should be eliminated
     Each method has 2 types: with 2 numbers or with 3 numbers. So in total there are 4 searches
     Eliminate ghosts directly on the board, also return a signal whether if any elimination is executed
  """
  # Make a deep copy of the board so later we can compare and check if board has changed after 4 searches are finished
  puzzle_old = copy.deepcopy(puzzle)

  # Method 1: Type 2 numbers
  puzzle = dualAssistDups(puzzle, ghost_gang)
  #puzzle = dualAssistTrips(puzzle, ghost_gang)      #Type 3 numbers is to be implemented

  # Method 2: (both types are to be implemented)
  # puzzle = dualAssistDouble(puzzle, ghost_gang)
  # puzzle = dualAssistTriple(puzzle, ghost_gang)

  change = False if puzzle == puzzle_old else True
  return puzzle, change

def dualAssistDups(puzzle, ghost_gang):
  '''Assistant for dualElim, this is Method 1 type 2 numbers: If 2 numbers can only be in 2 slots, then ghosts of other numbers
     should be removed from these 2 slots. Searches are done in all 3 area types: rows, collumns and blocks'''
  change = True
  # loop until no new elimination. Loop is needed because after an elimination, numbers that used to be in more than 2 slots
  # can now be in only 2 slots, which is now valid to be pairs with another number, and might enable more eliminations
  while change:
    change = False
    # search in Rows
    for row_i, row in enumerate(ghost_gang[0]):
      dups = [num for num in row if len(row[num]) == 2]  # collect all numbers that might be valid pairs
      pairs = []  # list of actual valid pairs
      # Find the pairs
      while len(dups) > 1:
        for d in dups[1:]:
          if row[dups[0]] == row[d]:
            pairs.append((dups[0], d))
            break
        dups.pop(0)
      # If the slots of the pairs have other ghosts, then remove those ghosts
      while len(pairs):
        num1, num2 = pairs[0][0], pairs[0][1]
        col1, col2 = row[num1][0], row[num1][1]
        if len(puzzle[row_i][col1]) > 2 or len(puzzle[row_i][col2]) > 2:
          puzzle[row_i][col1] = [num1, num2]
          puzzle[row_i][col2] = [num1, num2]
          change = True
        pairs.pop(0)
    # search in Cols
    for col_i, col in enumerate(ghost_gang[1]):
      dups = [num for num in col if len(col[num]) == 2]
      pairs = []
      while len(dups) > 1:
        for d in dups[1:]:
          if col[dups[0]] == col[d]:
            pairs.append((dups[0], d))
            break
        dups.pop(0)
      while len(pairs):
        num1, num2 = pairs[0][0], pairs[0][1]
        row1, row2 = col[num1][0], col[num1][1]
        if len(puzzle[row1][col_i]) > 2 or len(puzzle[row2][col_i]) > 2:
          puzzle[row1][col_i] = [num1, num2]
          puzzle[row2][col_i] = [num1, num2]
          change = True
        pairs.pop(0)
    # search in blocks
    for square in ghost_gang[2]:
      dups = [num for num in square if len(square[num]) == 2]
      pairs = []
      while len(dups) > 1:
        for d in dups[1:]:
          if square[dups[0]] == square[d]:
            pairs.append((dups[0], d))
            break
        dups.pop(0)
      while len(pairs):
        num1, num2 = pairs[0][0], pairs[0][1]
        coord1, coord2 = square[num1][0], square[num1][1]
        if len(puzzle[coord1[0]][coord1[1]]) > 2 or len(puzzle[coord2[0]][coord2[1]]) > 2:
          puzzle[coord1[0]][coord1[1]] = [num1, num2]
          puzzle[coord2[0]][coord2[1]] = [num1, num2]
          change = True
        pairs.pop(0)
  return puzzle

def sudoku(puzzle):
  '''Main'''
  # setup the board and do the first basic elimination of ghosts from given numbers
  puzzle, new_num = initBoard(puzzle)
  puzzle = linealElim(puzzle, new_num)
  change = False
  printer(puzzle)

  # Loop until no more elimination can be found. Every time an elimination is executed, loop starts again
  while len(new_num) != 0 or change:
    puzzle, new_num, ghost_gang = searchNewNum(puzzle)

    # 1 Elimination of ghosts using real numbers
    if len(new_num):
      puzzle = linealElim(puzzle, new_num)
      continue

    # 2 Elimination of ghosts using ghosts that on same line
    puzzle, change = ghostElim(puzzle, ghost_gang[2])
    if change: continue

    # 3 Elimination of ghosts using 2 ghosts num that are in 2 same slots
    puzzle, change = dualElim(puzzle, ghost_gang)
    if change: continue

    ######### Testing area, print final board and the ghost list in blocks
    printer(puzzle)  ##################################################################
    for row in ghost_gang[2]:   ##################################################################
      print(row)   ##################################################################
  return puzzle


# this is the Evil puzzle which is not solved yet
puzzle = [[5,0,0,0,4,0,0,0,6],
          [0,9,0,5,0,3,0,1,0],
          [0,0,1,0,0,0,5,0,0],
          [0,2,0,3,0,9,0,8,0],
          [9,0,0,0,1,0,0,0,5],
          [0,1,0,8,0,4,0,2,0],
          [0,0,2,0,0,0,8,0,0],
          [0,4,0,9,0,7,0,5,0],
          [3,0,0,0,2,0,0,0,4]]
puzzle = sudoku(puzzle)


'''
All solved sudoku
[[0,0,0,0,0,0,0,0,0],
          [0,0,0,0,0,0,0,0,0],
          [0,0,0,0,0,0,0,0,0],
          [0,0,0,0,0,0,0,0,0],
          [0,0,0,0,0,0,0,0,0],
          [0,0,0,0,0,0,0,0,0],
          [0,0,0,0,0,0,0,0,0],
          [0,0,0,0,0,0,0,0,0],
          [0,0,0,0,0,0,0,0,0]]
[[0,0,0,0,3,0,6,0,0],
          [0,0,0,2,0,0,4,0,0],
          [3,0,0,8,6,4,0,9,0],
          [0,6,2,0,0,0,0,0,9],
          [5,0,0,9,0,1,0,0,2],
          [4,0,0,0,0,0,5,1,0],
          [0,8,0,4,9,6,0,0,3],
          [0,0,5,0,0,2,0,0,0],
          [0,0,9,0,7,0,0,0,0]]
[[0,0,0,6,1,0,0,0,0],
          [4,0,0,0,0,2,0,1,6],
          [0,6,7,0,0,9,8,0,0],
          [0,0,9,2,0,0,4,0,0],
          [0,4,0,0,0,0,0,5,0],
          [0,0,2,0,0,4,1,0,0],
          [0,0,6,1,0,0,2,9,0],
          [7,5,0,9,0,0,0,0,4],
          [0,0,0,0,3,6,0,0,0]]
  [[0,0,0,0,0,0,0,0,2],
          [0,0,0,0,0,0,9,4,0],
          [0,0,3,0,0,0,0,0,5],
          [0,9,2,3,0,5,0,7,4],
          [8,4,0,0,0,0,0,0,0],
          [0,6,7,0,9,8,0,0,0],
          [0,0,0,7,0,6,0,0,0],
          [0,0,0,9,0,0,0,2,0],
          [4,0,8,5,0,0,3,6,0]]
  [[2,4,0,0,0,0,0,8,6],
          [0,0,3,0,0,0,0,0,0],
          [1,0,0,0,0,2,5,0,0],
          [5,9,0,0,1,0,0,0,2],
          [0,0,7,0,0,0,3,0,0],
          [8,0,0,0,4,0,0,9,7],
          [0,0,5,8,0,0,0,0,3],
          [0,0,0,0,0,0,6,0,0],
          [3,2,0,0,0,0,0,1,9]]
'''


