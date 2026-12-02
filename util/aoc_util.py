filename = "in.txt"

# get the whole inputfile as one string
def in_file() -> str:
    with open(filename) as f:
        return f.read()

# can also be used as a map of characters since strings can be accesed like arrays
def in_lines():
    with open(filename) as f:
        lines = f.readlines()

        return [line.strip() for line in lines]

def in_split(token: str) -> list[list[str]]:
    with open(filename) as f:
        lines = f.readlines()

        lines = [line.strip() for line in lines]

        return [line.split(token) for line in lines]

# split by double new line symbols
def in_block_line_split() -> list[list[str]]:
    with open(filename) as f:
        text = f.read()

        blocks = text.split("\n\n")

        lines = [block.split("\n") for block in blocks]

        return lines