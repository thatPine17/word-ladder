from string import ascii_lowercase

import bfs


def generate_neighbours(word, dictionary):
    set_of_same_length_words = dictionary.get(len(word), set())
    neighbours = set()

    if len(set_of_same_length_words) == 0:
        return neighbours

    for i in range(len(word)):
        for letter in ascii_lowercase:
            if letter == word[i]:
                continue

            potential_neighbour = word[:i] + letter + word[i + 1 :]

            if potential_neighbour in set_of_same_length_words:
                neighbours.add(potential_neighbour)

    return neighbours


def find_ladder(start, end, dictionary):
    return bfs.find_ladder(start, end, dictionary, generate_neighbours)
