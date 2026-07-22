def sorter(mapped_data):

    mapped_data.sort(key=lambda x: x[0])

    grouped = {}

    for key, value in mapped_data:

        if key not in grouped:
            grouped[key] = []

        grouped[key].append(value)

    return grouped