import csv


def ReadPuzzle(filename):
    puzzle = []
    rows = csv.reader(open('C:\\Users\\User\\Desktop\\sara\\sudoku\\sudoku\\puzzle.csv'))
    for row in rows:
        puzzle.append(row)
    for i in range(9):
        for j in range(9):
            puzzle[i][j] = int(puzzle[i][j])
    return puzzle

def CalculateJ(puzzle):
    J=0
    for i in range(9):
        for j in range(9):
            # There cannot be the same number more than once on a row
            if not IsUnique(GetRow(puzzle,i)):
             J+=1
           
            # There cannot be the same number more than once on a column
            elif not IsUnique(GetColumn(puzzle,j)):
             J+=1
                 
    # there cannot be the same number more than once in a 3x3 block
            elif not IsUnique(GetSubGrid(puzzle,i,j)):
              J+=2
                 
    return J
def GetRow(puzzle,row):
    return puzzle[row]

def GetColumn(puzzle,column):
    return [row[column] for row in puzzle]

def GetSubGrid(puzzle,i,j):
    my_list = [row[3*j:3*j+3] for row in puzzle[3*i:3*i+3]]
    return [x for row in my_list for x in row]

def RemoveZeros(my_list):
    return [x for x in my_list if x!=0]

def IsUnique(my_list):
    my_list = RemoveZeros(my_list)
    my_set = set(my_list)
    return True if len(my_set) == len(my_list) else False
def PlaceElement(puzzle):
    for i in range(9):
        for j in range(9):
         if puzzle[i][j] ==0:
            for k in range(1,10):
             puzzle[i][j] = k
             J= CalculateJ(puzzle)
             if J==0:
                 flag = PlaceElement(puzzle) 
                 if flag is True:
                        return True
                 else:
                        puzzle[i][j]= 0
             return False
    return True
                
                

    