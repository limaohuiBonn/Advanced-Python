class MyIter:
    def __init__(self, str_):
        self.str = str_
        self.idx = 0

    def __iter__(self):
        # return self
        return iter(self.str)

    def __next__(self):
        if self.idx < len(self.str):
            alpha = self.str[self.idx]
            self.idx += 1
            return alpha
        else:
            raise StopIteration


def myiter(str_):
    idx = 0
    while idx < len(str_):
        alpha = str_[idx]
        idx += 1
        yield alpha


for a in myiter("Hello, World!"):
    print(a)
