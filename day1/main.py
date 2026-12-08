from collections import namedtuple, defaultdict
from unittest.async_case import IsolatedAsyncioTestCase


class IdFrequencyPair:
    def __init__(self, _id):
        self.id = _id
        self.frequency = 1

id_to_frequency_pair = dict()
frequency_to_id_pair = defaultdict(list)
max_frequencies: list[int] = [0, 0, 0]

with open('puzzle_input.txt', 'r') as puzzle_input:
    for line_index, id_as_string in enumerate(puzzle_input):
        id_as_int = int(id_as_string)
        pair = None
        if id_as_int not in id_to_frequency_pair:
            pair: IdFrequencyPair = IdFrequencyPair(id_as_int)
            id_to_frequency_pair[id_as_int] = IdFrequencyPair(id_as_int)
            frequency_to_id_pair[pair.frequency].append(pair.id)
        else:
            pair: IdFrequencyPair = id_to_frequency_pair[id_as_int]
            frequency_to_id_pair[pair.frequency].remove(pair.id)
            pair.frequency += 1
            frequency_to_id_pair[pair.frequency].append(pair.id)
        for index, frequency in enumerate(max_frequencies):
            if frequency < pair.frequency:
                max_frequencies[index] = pair.frequency
                break

max_frequencies_set = set(max_frequencies)
most_frequent_id_pairs = set()
for frequency in max_frequencies_set:
    most_frequent_id_pairs = most_frequent_id_pairs.union(frequency_to_id_pair[frequency])

multiplied_value = 1
for id_to_frequency_pair in most_frequent_id_pairs:
    multiplied_value *= id_to_frequency_pair
print(f'Most common ids multiplied: {multiplied_value}')

print(frequency_to_id_pair[1])
print(frequency_to_id_pair[2])