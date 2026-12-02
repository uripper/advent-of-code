with open("sample.txt", "r") as f:
    sample = [line.strip() for line in f.readlines()][0]

with open("test.txt", "r") as f:
    test = [line.strip() for line in f.readlines()][0]


cycle = {
    "r":1,
    "o":2,
    "y":3,
    "g":4,
    "b":5,
    "v":6,
}

def sort_instructions(instructions: str) -> list[str]:
    new_instructions = list(instructions)
    new_instructions.sort(key=lambda x: (x != "r", -cycle[x]))
    return new_instructions

def travel(instructions: str | list[str]) -> int:
    distance = 0
    last = "r"

    for instruction in instructions:
        distance += (cycle[instruction] - cycle[last]) % 6 or 6
        last = instruction

    return distance

if __name__ == "__main__":
    last = "r"
    # Part 1
    distance = travel(test)

    print(f"Part 1 results: {distance}")


    # Part 2
    ins = sort_instructions(test)
    n_distance = travel(ins)

    print(f"Part 2 results: {n_distance}")


