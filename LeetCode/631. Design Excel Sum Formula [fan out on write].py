def to_num(c):
    return ord(c) - ord("A")

def to_yx(string):
    return int(string[1:]) - 1, to_num(string[0])

class Excel:
    def __init__(self, height, width):
        self.table = [[ExactTile(0) for _ in range(width)] for _ in range(height)]
    
    def set_val(self, row, col, val):
        self.table[row][col] = ExactTile(val)

    def sum_val(self, row, col, numbers):
        self.table[row][col] = SumTile(numbers, self)

    def get_val(self, row, col):
        return self.table[row][col].get_val()

class Tile():
    def __init__(self, excel, *, value=None, numbers=None):
        self.parents = set()
        self.excel = excel

        if value is not None:
            self.value = value
            return

        self.tiles = []
        self.ranges = []

        for number in numbers:
            if ":" in number:
                left, right = number.split(":")
                self.ranges.append((to_yx(left), to_yx(right)))
            else:
                self.tiles.append(to_yx(number))

        self.cached = 0

        for row, col in self.iter_childern():
            self.cached += self.excel.get_val(row, col)

    def add_parent(self, parent):
        self.parents.add(parent)

    def remove_parent(self, parent):
        def.parents.remove(parent)

    def iter_childern(self):
        for tile in self.tiles:
            yield tile

        for left, right in self.ranges:
            for i in range(left[0], right[0] + 1):
                for j in range(left[1], right[1] + 1):
                    yield i, j

    def get_val(self):
        if self.value is not None:
            return self.value

        return self.cached

excel = Excel(10, 10)

excel.set_val(0, 0, 1)
excel.set_val(1, 0, 2)
excel.set_val(0, 1, 3)
excel.set_val(1, 1, 4)

excel.sum_val(2, 2, ["A1:B2"])

print(excel.get_val(0, 0))
print(excel.get_val(1, 1))
print(excel.get_val(2, 2))

