

"""
checkpoints go
r o y g b v r o y g b v etc
so distance from one color to any other is constant
e.g. r->o = 1 o->b = 3

r = 0
o = 1
y = 2
g = 3
b = 4
v = 5

r to o = 1-0 = 1
o to r - 0-1 = -1 + 6 = 5

"""

colorMap = {
    'r': 0,
    'o': 1,
    'y': 2,
    'g': 3,
    'b': 4,
    'v': 5
}

longestMap = {
     'r': ['r', 'v', 'b', 'g', 'y', 'o'],
     'o': ['o', 'r', 'v', 'b', 'g', 'y'],
     'y': ['y', 'o', 'r', 'v', 'b', 'g'],
     'g': ['g', 'y', 'o', 'r', 'v', 'b'],
     'b': ['b', 'g', 'y', 'o', 'r', 'v'],
     'v': ['v', 'b', 'g', 'y', 'o', 'r']
}

def distance(start, end):
    diff = colorMap[end] - colorMap[start]
    if diff < 1:
        diff += 6
    return diff

def programLength(programString):
    totalDist = 0
    for k in range(len(programString)-1):
        totalDist += distance(programString[k], programString[k+1])

    return totalDist

def maximizeLength(programString):
    maximalString = ""
    appearances = {}
    for letter in programString:
            if letter in appearances.keys():
                appearances[letter] += 1
            else:
                 appearances[letter] = 1
    cur = 'r'
    while(appearances.keys()):
        best = longestMap[cur]
        for next in best:
                if next in appearances.keys():
                    maximalString += next
                    appearances[next] -= 1
                    cur = next
                    if appearances[next] == 0:
                        del(appearances[next])
                    break
    return maximalString

def Main():
    inputString = ""
    with open("input/day2Input.txt", 'r') as infile:
            for line in infile:
                inputString = line
    print(f"Total program distance: {programLength("r" + inputString)}")
    maxString = maximizeLength(inputString)
    print(maxString)
    print(f"Maximal program distance: {programLength("r" + maxString)}")

if __name__ == "__main__":
    Main()