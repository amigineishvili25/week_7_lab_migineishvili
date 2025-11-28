def q(x):
    if x == 0:
        return 1
    return x * q(x-1)

print(q(5))

