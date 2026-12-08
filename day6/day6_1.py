import math

lines = []
with open("in.txt") as f:
    lines = f.readlines()
    lines = [line.strip() for line in lines]

nodes = set()
edges = set()

# get all nodes and edges
for con in lines:
    comps = con.split("-")
    fir = int(comps[0])

    nodes.add(fir)

    for sec in comps[1].split(","):
        sec = int(sec)
        nodes.add(sec)

        edges.add((fir, sec))
        edges.add((sec, fir))

# assume that the grid is a square and that the length of the sides is odd
# otherwise finding the middle point would make no sense

size = int(math.sqrt(len(nodes)))
middle = math.ceil(size / 2)

def edgesForNode(node: int) -> set[tuple[int, int]]:
    return set(filter(lambda edge: edge[0] == node, edges))

def findCorners() -> set[int]:
    corners = set()
    for node in nodes:
        if len(edgesForNode(node)) == 2:
            corners.add(node)
    return corners

def twoStepReachable(curNode: int, fromNode: int, testNode: int) -> bool:
    testEdges = set(filter(lambda edge: edge[1] != curNode, edgesForNode(testNode)))

    testNodes = {edge[1] for edge in testEdges}
    newNodes = set()

    for node in testNodes:
        newNodes = newNodes.union({edge[1] for edge in edgesForNode(node)})

    return fromNode in newNodes

def isBorderNode(node: int):
    nodeEdges = edgesForNode(node)

    return len(nodeEdges) <= 3

def isCenterNode(node: int):
    nodeEdges = edgesForNode(node)

    return len(nodeEdges) == 4

def adjacentNodes(node: int) -> set[int]:
    return {edge[1] for edge in edgesForNode(node)}

def traverseBorder(startNode: int, length: int) -> int:
    # the startNode has to be a corner 
    prvNode = startNode
    nextNode = edgesForNode(startNode).pop()[1]

    for _ in range(length):
        testNodes = adjacentNodes(nextNode)
        testNodes.remove(prvNode)

        for node in testNodes:
            if isBorderNode(node):
                prvNode = nextNode
                nextNode = node
                break

    return nextNode

def goToCenter(borderNode: int, length: int) -> int:
    prvNode = borderNode
    nextNodes = adjacentNodes(borderNode)

    nextNode = nextNodes.pop()
    while not isCenterNode(nextNode):
        nextNode = nextNodes.pop()

    # get into the middle with the twoStepReachable function
    for _ in range(length - 2):
        nextNodes = adjacentNodes(nextNode)
        nextNodes.remove(prvNode)

        for node in nextNodes:
            if not twoStepReachable(nextNode, node, prvNode):
                prvNode = nextNode
                nextNode = node
                break
    return nextNode

corners = findCorners()
borderNode = traverseBorder(corners.pop(), middle - 2)
centerNode = goToCenter(borderNode, middle)

print(centerNode)