def checkSquare(field, x, y, i, j):
    if (j>x): return 0
    try:
        return  1 if (field[x][y] == '#' and field[x+i][y+j] == '#' and field[x-j][y+i] == '#' and field[x+i-j][y+i+j] == '#') else 0
    except:
        return 0

def countSquares(field):
    squares = 0
    for y in range(len(field)-1):
        for x in range(len(field[0])-1):
            if field[x][y] != '#':
                continue
            maxSize = min(len(field[0])-x-1, len(field)-y-1)
            for size in range(maxSize, 0, -1):
                squares += checkSquare(field, x, y, size, 0)
    return squares

def countSquaresWithRotation(field):
    squares = 0
    for y in range(len(field)-1):
        for x in range(len(field[0])-1):
            if field[x][y] != '#':
                continue
            maxSize = len(field)-y-1
            for size in range(maxSize, 0, -1):
                for k in range(1, size+1):
                    squares += checkSquare(field, x, y, k, size-k)
    return squares

def Main():
    field = []
    with open("input/day3Input.txt") as infile:
        for line in infile:
            field.append(list(line.strip()))
    print(f"There are {countSquares(field)} squares in the field")
    print(f"Counting rotation there are {countSquaresWithRotation(field)} squares in the field")

if __name__ == "__main__":
    Main()

"""
Rotated squares:
for a regular square with side length s, we just need to check (x,y) (x+s,y) (x,y+s) and (x+s,y+s)
for a rotated square, need to break it into all pairs i+j=s and check (x,y) (x+i,y+j), (x-j,y+i) and (x+i-j, y+j=i)

does this generalize?
s=2 i=0 j=2 (x,y) (x+0,y+2) (x-2,y+0) (x+0-2,y+2+0) (base square starting at bottom right corner)
s=2 i=1 j=1 (x,y) (x+1,y+1) (x-1,y+1) (x+1-1,y+1+1) (rotated square starting at bottom)
s=2 i=2 j=0 (x,y) (x+2,y+0) (x=0,y+2) (x+2-0,y+2+0) (base square starting at bottom left corner)

maybe we only want to check when i>=j? try more cases

s=3 i=0 j=3 (x,y) (x+0,y+3) (x-3,y+0) (x+0-3,y+3+0) (base square starting at bottom right)
s=3 i=1 j=2 (x,y) (x+1,y+2) (x-2,y+1) (x+1-2,y+2+1) (rotated square starting at bottom)
s=3 i=2 j=1 (x,y) (x+2,y+1) (x-1,y+2) (x+2-1,y+1+2) (different rotated square starting at bottom)
"""


