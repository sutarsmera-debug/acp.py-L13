def print_mirrored_triangle(rows):
    for i in range(1, rows + 1):
        spaces = " " * (rows - i)
        stars = "*" * i
        print(spaces + stars)

num_rows = 5
print_mirrored_triangle(num_rows)