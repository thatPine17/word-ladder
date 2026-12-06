from collections import defaultdict

import bfs


def build_pattern_map(set_of_words):
    # call for a specific length

    patterns = defaultdict(set)
    for word in set_of_words:
        for i in range(len(word)):
            pattern = word[:i] + "*" + word[i + 1 :]
            patterns[pattern].add(word)

    return dict(patterns)


def generate_neighbours(word, patterns):
    neighbours = set()

    for i in range(len(word)):
        pattern = word[:i] + "*" + word[i + 1 :]
        bucket = patterns.get(pattern, set())
        neighbours |= bucket

    neighbours.discard(word)
    return neighbours


def find_ladder(start, end, pattern_map):
    return bfs.find_ladder(start, end, pattern_map, generate_neighbours)
