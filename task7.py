def make_matrix(size, value=0):
    if isinstance(size, int):
        width = size
        height = size
    else:
        width, height = size

    matrix = []
    for _ in range(height):
        row = [value] * width
        matrix.append(row)

    return matrix

