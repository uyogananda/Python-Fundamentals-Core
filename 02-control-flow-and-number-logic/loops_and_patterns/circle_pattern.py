r = 5  # radius

for i in range(-r, r+1):
    for j in range(-r, r+1):
        if i*i + j*j <= r*r:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()


r = 5

for i in range(-r, r+1):
    for j in range(-r, r+1):
        dist = i*i + j*j
        if r*r - r <= dist <= r*r + r:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()

r = 5 # radius

for i in range(-r, r+1):
    for j in range(-2*r, 2*r+1):   # stretch width
        if i*i + (j*0.5)*(j*0.5) <= r*r:
            print("*", end="")
        else:
            print(" ", end="")
    print()

r = 7

for i in range(-r, r+1):
    for j in range(-2*r, 2*r+1):
        x = j * 0.5   # adjust width
        y = i
        if x*x + y*y <= r*r:
            print("*", end="")
        else:
            print(" ", end="")
    print()