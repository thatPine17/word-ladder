from collections import defaultdict, deque


def find_ladder(start, end, neighbour_data, generate_neighbours):
    queue = deque([start])
    visited = {start}
    words_at_depth = defaultdict(set)
    words_at_depth[0] = {start}
    parents_map = {}  # word : parent

    depth = 0
    while queue:
        depth += 1
        for _ in range(len(queue)):
            parent = queue.popleft()
            for neighbour in generate_neighbours(parent, neighbour_data):
                if neighbour not in visited:
                    visited.add(neighbour)
                    parents_map[neighbour] = parent
                    words_at_depth[depth].add(neighbour)
                    queue.append(neighbour)

                    if neighbour == end:
                        path = [end]

                        while neighbour != start:
                            path.append(parents_map[neighbour])
                            neighbour = parents_map[neighbour]

                        return path[::-1]

    return []
