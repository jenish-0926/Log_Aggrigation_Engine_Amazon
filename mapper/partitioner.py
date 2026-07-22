def partition(key, number_of_reducers):

    hash_value = 0

    for ch in key:
        hash_value = (hash_value * 31 + ord(ch))

    return hash_value % number_of_reducers