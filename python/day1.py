def mostCommonIds(ids, numMostCommon):
    idAppearances = {}
    mostCommon = []
    for id in ids:
        if id in idAppearances.keys():
            idAppearances[id] += 1
        else:
            idAppearances[id] = 1
    for _ in range(numMostCommon):
        idMax = max(idAppearances.values())
        for id in idAppearances:
            if idAppearances[id] == idMax:
                mostCommon.append(id)
                del(idAppearances[id])
                break

    return mostCommon

def leastCommonIds(ids, numLeastCommon):
    idAppearances = {}
    leastCommon = []
    for id in ids:
        if id in idAppearances.keys():
            idAppearances[id] += 1
        else:
            idAppearances[id] = 1
    for _ in range(numLeastCommon):
        idMin = min(idAppearances.values())
        for id in idAppearances:
            if idAppearances[id] == idMin:
                leastCommon.append(id)
                del(idAppearances[id])
                break

    return leastCommon


def Main():
    input = []
    with open("input/day1Input.txt", 'r') as infile:
        for line in infile:
            input.append(int(line.strip()))
    ids = mostCommonIds(input, 3)
    prod = 1
    for id in ids:
        prod = prod * id
    print(f"product of 3 most common: {prod}")

    ids = leastCommonIds(input, 3)
    prod = 1
    for id in ids:
        prod = prod * id
    print(f"product of 3 least common: {prod}")

if __name__ == "__main__":
    Main()