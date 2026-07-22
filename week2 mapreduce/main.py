import os

from splitter import splitter
from mapper import mapper
from partitioner import partition
from sorter import sorter
from reducer import reducer

NUMBER_OF_REDUCERS = 2

# Splitter
lines = splitter("input.csv")

# Mapper
mapped_data = []

for line in lines:
    mapped_data.extend(mapper(line))

# Create intermediate folder
os.makedirs("intermediate", exist_ok=True)

# Partitioner
partitions = [[] for _ in range(NUMBER_OF_REDUCERS)]

for key, value in mapped_data:
    reducer_id = partition(key, NUMBER_OF_REDUCERS)
    partitions[reducer_id].append((key, value))

# Write partition files
for i in range(NUMBER_OF_REDUCERS):
    with open(f"intermediate/partition_{i}.txt", "w") as file:
        for key, value in partitions[i]:
            file.write(f"{key}\t{value}\n")

# Read, Sort and Reduce
for i in range(NUMBER_OF_REDUCERS):

    data = []

    with open(f"intermediate/partition_{i}.txt", "r") as file:
        for line in file:
            key, value = line.strip().split("\t")
            data.append((key, int(value)))

    grouped = sorter(data)

    print(f"\nReducer {i} Output")

    for key in sorted(grouped.keys()):
        result = reducer(key, grouped[key])
        print(result)