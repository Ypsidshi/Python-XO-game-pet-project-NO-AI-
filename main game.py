"""
Hello, Players!
X0-game

Turn of Player1
Your sign is - X

Field:
        | - | - | - |
        | - | - | - |
        | - | - | - |

Choose the cell, please!

menu:
1. Choose the cell
2. exit
"""

field = [[0, 0, 0], #матрицу нужно обязательно инициализировать значениями, чтобы обращаться по [][]
         [0, 0, 0],
         [0, 0, 0]]

ExitMarker = 0
PlayerMarker = 1
CellIsNotEmptyMarker = 0
print(f"Hello, Players!")
print(f"X0-game")

while (ExitMarker == 0):
    if PlayerMarker:
        print(f"Player{PlayerMarker}: Your sign is - {PlayerMarker}")
    print(f"Field:")

    for stroke in field: #так как матрица выглядит как [[], [], []], то такая конструкция будет выводить []
        print(stroke)

    print(f"Choose the cell!")

    print(f"menu:")
    print(f"1. Choose the cell")
    print(f"2. exit")

    choose = int(input())
    if choose == 1:
        while CellIsNotEmptyMarker == 0:
            print("choose column and stroke (1-3)! \n One sign for one stroke!")
            print("choose column:")
            column = int(input()) - 1
            print("choose stroke:")
            stroke = int(input()) - 1
            if field [stroke][column] != 0:
                print("this cell is not empty!\n try again!")
                CellIsNotEmptyMarker += 1
            else:
                CellIsNotEmptyMarker -= 1
        else:
            if PlayerMarker == 1:
                field[stroke][column] = 1
            else:
                field[column][stroke] = 2
            if PlayerMarker != 1:
                PlayerMarker -= 1
            else:
                PlayerMarker += 1
    else:
        print("bye-bye!")
        ExitMarker += 1
