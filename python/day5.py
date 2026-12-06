from itertools import product

class MicrowaveValue:
    def __init__(self, value=0):
        if value == 0:
            self.value = ''
        else:
            self.value = str(value)

    def __int__(self):
        return 0 if self.value == '' else int(self.value)

    def __repr__(self):
        return "0" if self.value == '' else self.value

    def __add__(self, other):
        return self.value + str(other)

    def __mul__(self, other):
        return str(int(self) * other)

    def __truediv__(self, other):
        return str(int(self) // other)

    def reset(self):
        self.value = ''

    def replace(self, x, y):
        return str(self).replace(str(x), str(y))

    def oct(self):
        return oct(int(self))[2:]

    def bksp(self):
        return self.value[0:-1]

    def press(self, button):
        button = button[1:-1]
        if button.isdigit():
            newVal = self + int(button[0])
        elif button[0].isdigit():
            newVal = self.replace(button[0], button[3])
        elif button[0] == '*':
            newVal = self * int(button[1])
        elif button[0] == '/':
            newVal = self / int(button[1])
        elif button == "oct":
            newVal = self.oct()
        elif button == "bksp":
            newVal = self.bksp()
        else:
            raise ValueError("Improper button")
        if len(newVal) <= 4:
            self.value = newVal
        return int(self)

def dfs(buttons, start):
    visited = set()
    stack = [start]

    while stack:
        node = stack.pop()
        if node not in visited:
            visited.add(node)
            for button in buttons:
                stack.append(MicrowaveValue(node).press(button))
    return visited

def Main():
    with open("input/day5Input.txt", 'r') as infile:
        for line in infile:
            buttons = line.split(' ')
    print(buttons)
    buttonCombos = [(button,) for button in buttons] + list(product(buttons, repeat=2)) + list(product(buttons, repeat=3))
    print(f"There are {len(buttonCombos)} combinations of the given buttons")
    nums = set()
    m = MicrowaveValue()
    for buttonCombo in buttonCombos:
        m.reset()
        for button in buttonCombo:
            m.press(button)
        nums.add(int(m))
    print(f"With three or less button presses, {len(nums)} numbers can be made with a sum of {sum(nums)}")
    nums = dfs(buttons, 0)
    print(f"With any number of button presses, {len(nums)} numbers can be made with a sum of {sum(nums)}")

if __name__ == "__main__":
    Main()