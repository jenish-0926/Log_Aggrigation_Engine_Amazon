def mapper(line):

    output = []

    products = line.strip().split()

    for product in products:
        output.append((product, 1))

    return output