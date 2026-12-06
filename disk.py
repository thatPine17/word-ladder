import os
import pickle

from precompute import build_pattern_map

SUFFIX = "_pattern_maps.pkl"


def write_pattern_maps(source, dictionary):
    path = "data/" + source + SUFFIX

    os.makedirs("data", exist_ok=True)
    maps = {}
    for length, words in dictionary.items():
        maps[length] = build_pattern_map(words)
    with open(path, "wb") as f:
        pickle.dump(maps, f)
    return maps


def read_pattern_maps(source):
    path = "data/" + source + SUFFIX

    try:
        with open(path, "rb") as f:
            return pickle.load(f)
    except (FileNotFoundError, pickle.UnpicklingError):
        return False
