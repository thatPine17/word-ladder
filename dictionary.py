from collections import defaultdict


def load_words(source_path):
    dictionary = defaultdict(set)

    with open(source_path, "r") as file:
        for line in file:
            line = line.strip().lower()
            if line.isalpha():
                dictionary[len(line)].add(line)

    return dict(dictionary)
