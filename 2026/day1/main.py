from collections import Counter

with open("sample.txt", "r") as f:
    sample = [line.strip() for line in f.readlines()]

with open("test.txt", "r") as f:
    test = [line.strip() for line in f.readlines()]

def count_most_common(lines: list[str], k: int):
    counter = Counter(lines)
    return counter.most_common(k)

def count_least_common(lines: list[str], k: int):
    counter = Counter(lines)
    return counter.most_common()[:-k-1:-1]

def get_product(nums: list[int]) -> int:
    product = 1
    for num in nums:
        product *= num
    return product


if __name__ == "__main__":
    print("Sample most common:")
    print(count_most_common(sample, 3))
    print("Test most common:")
    print(count_most_common(test, 3))
    print("Sample product of first 3:")
    print(get_product([int(num) for num, count in count_most_common(sample, 3)]))
    print("Test product of first 3:")
    print(get_product([int(num) for num, count in count_most_common(test, 3)]))
    print("Sample least common:")
    print(count_least_common(sample, 3))
    print("Test least common:")
    print(count_least_common(test, 3))
    print("Sample product of least common:")
    print(get_product([int(num) for num, count in count_least_common(sample, 3)]))
    print("Test product of least common:")
    print(get_product([int(num) for num, count in count_least_common(test, 3)]))
