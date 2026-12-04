from itertools import combinations

with open("sample.txt", "r") as f:
    sample = [line.strip() for line in f.readlines()]

with open("test.txt", "r") as f:
    test = [line.strip() for line in f.readlines()]


def count_squares(graph: list[str], count: int = 0) -> int:
    for tr in range(len(graph) - 1):
        for lc in range(len(graph[0]) - 1):
            if graph[tr][lc] == "#":
                rc = lc + 1
                while rc < len(graph[0]):
                    if graph[tr][rc] == "#":
                        br = tr + 1
                        while br < len(graph):
                            if graph[br][rc] == graph[br][lc] == "#":
                                if rc - lc == br - tr:
                                    count += 1
                            br += 1
                    rc += 1
    return count


def count_all_squares(graph: list[str]) -> int:
    points = {
        (r, c)
        for r in range(len(graph))
        for c in range(len(graph[0]))
        if graph[r][c] == "#"
    }

    seen_squares = set()

    for a, b in combinations(points, 2):
        ar, ac = a
        br, bc = b

        dr = br - ar
        dc = bc - ac

        # Clockwise rotation
        c = (ar + dc, ac - dr)
        d = (br + dc, bc - dr)

        if c in points and d in points:
            seen_squares.add(frozenset((a, b, c, d)))

        # Counterclockwise rotation
        c = (ar - dc, ac + dr)
        d = (br - dc, bc + dr)

        if c in points and d in points:
            seen_squares.add(frozenset((a, b, c, d)))

    return len(seen_squares)


def print_graph(graph):
    for row in graph:
        print(" ".join(row))
    print()


if __name__ == "__main__":
    current_graph = test

    # Part 1
    result = count_squares(current_graph)
    print(result)

    # Part 2
    result = count_all_squares(current_graph)
    print(result)
