import math


def change(a, c):
    if a == 0:
        return 0
    if len(c) == 0:
        return math.inf
    f = c[0]
    if f > a:
        return change(a, c[1:])
    else:
        u = 1 + change(a - f, c)
        l = change(a, c[1:])
        return min(u, l)


def giveChange(a, c):
    if a == 0:
        return [0, []]
    if len(c) == 0:
        return [math.inf, []]
    f = c[0]
    if f > a:
        return giveChange(a, c[1:])
    else:
        r = giveChange(a - f, c)
        if r[0] == math.inf:
            u = [math.inf, []]
        else:
            u = [r[0] + 1, [f] + r[1]]
        x = giveChange(a, c[1:])
        if u[0] < x[0]:
            return u
        else:
            return x


if __name__ == "__main__":
    print(change(48, [1, 5, 10, 25, 50]))
    print(change(48, [1, 7, 24, 42]))
    print(change(35, [1, 3, 16, 30, 50]))
    print(change(6, [4, 5, 9]))
    print(giveChange(48, [1, 5, 10, 25, 50]))
    print(giveChange(48, [1, 7, 24, 42]))
    print(giveChange(35, [1, 3, 16, 30, 50]))
    print(giveChange(6, [4, 5, 9]))
