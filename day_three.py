with open('day_three_input.txt') as file:
  forest = [(line.strip()) for line in file if line.strip()]

test = []
for i in range(7):
  test.append('#######')

def num_squares_at_point(arr, row, col):

  n = len(arr)
  res = 0

  for i in range(1, n - max(row,col)):
    for skew in range(i):
      upper_left = arr[row][col+skew]
      upper_right = arr[row+skew][col+i]
      bottom_left = arr[row+i-skew][col]
      bottom_right = arr[row+i][col+i-skew]
      if upper_left == '#' and upper_right == '#' and bottom_left == '#' and bottom_right == '#':
        res += 1
  return res

def num_squares(arr):
  n = len(arr)
  res = 0
  for row in range(n):
    for col in range(n):
      res += num_squares_at_point(arr, row, col)
  return res


print(num_squares(forest))









