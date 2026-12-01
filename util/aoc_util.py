filename = "in.txt"

def in_lines():
    with open(filename) as f:
        lines = f.readlines()

        return list(map(lambda x: x.strip(), lines))