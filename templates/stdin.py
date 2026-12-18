import sys
def debug(*args):
    print(*args, file=sys.stderr)
def tokens():
    for line in sys.stdin:
        yield from line.split()
reader = tokens()
def read_int():
    return int(next(reader))
def ints(n):
    return [read_int() for _ in range(n)]
def matrix(n,m):
    return [ints(m) for _ in range(n)]
def solve():
    pass
solve()
