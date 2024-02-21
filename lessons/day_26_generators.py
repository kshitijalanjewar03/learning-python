# Generators
def count_up(limit):
    n = 1
    while n <= limit:
        yield n
        n += 1
for x in count_up(3):
    print(x)
