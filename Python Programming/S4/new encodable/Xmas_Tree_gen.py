height = int(input("Enter the height of the Christmas tree: "))

for i in range(0, height):
    if i == 0:
        stars = "☆"
    else:
        stars = ("*" * (2 * i + 1))
    print(stars.center(height * 2 - 1))

    if i == height - 1:
        trunk = "|"
        print(trunk.center(height * 2 - 1))
