import math

def buildSubstring(code, length):
    subs = list('.'*length)
    for k in range(len(code)):
        if code[k] == '?' or subs[k%length] == code[k]:
            continue
        if subs[k%length] == '.':
            subs[k%length] = code[k]
        else:
            return False
    return True


def getInstructionsForBarcode(barcode):
    for k in range(1, len(barcode)):
        if buildSubstring(barcode, k):
            return k
    return len(barcode)

def Main():
    instructions = 0
    longCode = ""
    with open("input/day4Input.txt", 'r') as infile:
        for line in infile:
            instructions += getInstructionsForBarcode(line.strip())
            longCode += line.strip()
    print(f"{instructions} instructions needed to reprint these barcodes")
    print(f"{getInstructionsForBarcode(longCode)} instructions needed to print that as a long barcode")

if __name__ == "__main__":
    Main()