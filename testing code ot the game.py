
field = [[1, 2, 3], #матрицу нужно обязательно инициализировать значениями, чтобы обращаться по [][]
         [4, 5, 6],
         [7, 8, 9]]

print(field)

print("choose column and stroke (1-3)!")
column = int(input()) - 1
stroke = int(input()) - 1

field[column][stroke] = 0

print(field)

