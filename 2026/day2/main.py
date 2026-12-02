with open("sample.txt", "r") as f:
    sample = [line.strip() for line in f.readlines()]

with open("test.txt", "r") as f:
    test = [line.strip() for line in f.readlines()]

if __name__ == "__main__":
    print("Hello!")
