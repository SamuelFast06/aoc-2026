filename = "in.txt"

# can also be used as a map of characters since strings can be accesed like arrays
def in_lines():
    with open(filename) as f:
        lines = f.readlines()

        return list(map(lambda x: x.strip(), lines))

def in_split(token: str) -> list[list[str]]:
    with open(filename) as f:
        lines = f.readlines()

        lines = list(map(lambda line: line.strip(), lines))

        return list(map(lambda line: line.split(token), lines))

# split by double new line symbols
def in_block_line_split() -> list[list[str]]:
    with open(filename) as f:
        text = f.read()

        blocks = text.split("\n\n")

        lines = list(map(lambda block: block.split("\n"), blocks))

        return lines

print(in_block_line_split())