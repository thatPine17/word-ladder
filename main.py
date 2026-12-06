import dictionary
import disk
import naive
import precompute

SOURCE_OPTIONS = [
    ("unix_words", "/usr/share/dict/words"),
    ("sowpods", "data/sowpods.txt"),
]


def beautify_path(path):
    return " -> ".join(path)


def is_orphan(word, neighbour_data, generate_neighbours):
    return len(generate_neighbours(word, neighbour_data)) == 0


def is_a_word(word, words):
    return word in words.get(len(word), "")


if __name__ == "__main__":
    source_choice = input(
        "choose a source:\n1. unix words \n2. scrabble sowpods \n"
    ).strip()
    source, source_path = (
        SOURCE_OPTIONS[0] if source_choice == "1" else SOURCE_OPTIONS[1]
    )

    words = dictionary.load_words(source_path)

    choice = input("1. naive \n2. precompute (memory)\n3. precompute (disk)\n").strip()

    pattern_map = {}
    disk_pattern_map = {}
    while True:
        start = input("enter the first word (-1 to exit): ").strip().lower()
        if start == "-1":
            break
        elif not is_a_word(start, words):
            print(start + " is not a word!")
            continue
        end = input("enter the second word (must be same length): ").strip().lower()
        if not is_a_word(end, words):
            print(end + " is not a word!")
            continue

        if start == end:
            print(beautify_path([start, end]))
            continue

        if choice == "1":
            solver = naive
            data = words
        else:
            solver = precompute
            if choice == "2":
                if not pattern_map.get(len(start), {}):
                    pattern_map[len(start)] = precompute.build_pattern_map(
                        words[len(start)]
                    )

                data = pattern_map[len(start)]

            else:
                if not disk_pattern_map:
                    disk_pattern_map = disk.read_pattern_maps(source)
                    if not disk_pattern_map:
                        disk_pattern_map = disk.write_pattern_maps(source, words)

                data = disk_pattern_map[len(start)]

        path = solver.find_ladder(start, end, data)
        if path:
            print(beautify_path(path))
        else:
            if is_orphan(start, data, solver.generate_neighbours):
                print(start + " is an orphan!")
            elif is_orphan(end, data, solver.generate_neighbours):
                print(end + " is an orphan!")
            else:
                print("not found!")
