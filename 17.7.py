import sys
sys.setrecursionlimit(1000000)

class Вузол:
    def __init__(self, значення):
        self.значення = значення
        self.ліворуч = None
        self.праворуч = None


class Дерево:
    def __init__(self):
        self.корінь = None

    def Insert(self, значення):
        if self.корінь is None:
            self.корінь = Вузол(значення)
            return

        поточний = self.корінь

        while True:
            if значення < поточний.значення:
                if поточний.ліворуч is None:
                    поточний.ліворуч = Вузол(значення)
                    return
                поточний = поточний.ліворуч
            else:
                if поточний.праворуч is None:
                    поточний.праворуч = Вузол(значення)
                    return
                поточний = поточний.праворуч

    def IsSameTree(self, інше):
        def порівняти(перший, другий):
            if перший is None and другий is None:
                return 1

            if перший is None or другий is None:
                return 0

            if перший.значення != другий.значення:
                return 0

            return (
                порівняти(перший.ліворуч, другий.ліворуч)
                and порівняти(перший.праворуч, другий.праворуч)
            )

        return порівняти(self.корінь, інше.корінь)


n = int(input())
перший_масив = list(map(int, input().split()))

m = int(input())
другий_масив = list(map(int, input().split()))

перше_дерево = Дерево()
друге_дерево = Дерево()

for число in перший_масив:
    перше_дерево.Insert(число)

for число in другий_масив:
    друге_дерево.Insert(число)

print(перше_дерево.IsSameTree(друге_дерево))
