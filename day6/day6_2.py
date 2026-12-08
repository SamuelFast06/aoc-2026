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

coords1 = (47, 30)
coords2 = (29, 59)
coords3 = (56, 35)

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

# startNode has to be a border node
def goStraight(startNode: int, direction: int, length: int, x: int, handle) -> int:
    dico = dict()
    prvNode = startNode
    nextNode = direction
    idx = 0

    dico.update(handle(prvNode, x, idx))

    idx += 1
    dico.update(handle(nextNode, x, idx))

    # get into the middle with the twoStepReachable function
    for _ in range(length - 2):
        nextNodes = adjacentNodes(nextNode)        
        nextNodes.remove(prvNode)

        for node in nextNodes:
            if not twoStepReachable(nextNode, node, prvNode):
                prvNode = nextNode
                nextNode = node
                idx += 1
                dico.update(handle(nextNode, x, idx))
                break
    return dico

def findNodes():
    corners = findCorners()

    found = dict()

    def handle(node, x, y):
        dico = dict()
        match node:
            case 1:
                dico[1] = (x, y)
            case 2:
                dico[2] = (x, y)
            case 3:
                dico[3] = (x, y)
            case 2026:
                dico[2026] = (x, y)
        return dico

    root = corners.pop()
    nextNodes = adjacentNodes(root)
    direction = nextNodes.pop()
    nextNode = nextNodes.pop()

    for x in range(size):        
        found.update(goStraight(root, direction, size, x, handle))

        if x == size - 1:
            break

        nextNodes = adjacentNodes(nextNode)
        nextNodes.remove(root)

        if len(nextNodes) == 1:
            direction = nextNodes.pop()
            root = nextNode
        else:
            for node in nextNodes:
                if isCenterNode(node):
                    direction = node
                else:
                    root = nextNode
                    nextNode = node

    return found

found = findNodes()

s = found[2026]

dx = coords1[0] - found[1][0]
dy = coords1[1] - found[1][1]

for p in found:
    found[p] = (found[p][0] + dx, found[p][1] + dy)

#rotate
center = found[1]
while found[2] != coords2:    
    for p in found:        
        con = (found[p][0] - center[0], found[p][1] - center[1])        
        rot = (-con[1], con[0])
        found[p] = (center[0] + rot[0], center[1] + rot[1])
        print(found[p])    

#flip (not needed for my input :))
print(found)
print(dx, dy)
print(s)