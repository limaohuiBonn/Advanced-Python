def mygenerator(n):
    i = 0
    while i < n:
        result = i * i
        i += 1
        yield result


g = mygenerator(5)

print(next(g))
print(next(g))
print(next(g))
print(next(g))
print(next(g))
