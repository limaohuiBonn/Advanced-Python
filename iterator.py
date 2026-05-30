from collections.abc import Iterable, Iterator


class MyIterator:
    def __init__(self, num):
        self.num = num
        self.idx = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.idx < self.num:
            num = self.idx
            self.idx += 1
            return num
        else:
            raise StopIteration


myiter = MyIterator(5)
print("Iterable" if isinstance(myiter, Iterable) else "Not Iterable")
print("Iterator" if isinstance(myiter, Iterator) else "Not Iterator")

for num in myiter:
    print(num)
