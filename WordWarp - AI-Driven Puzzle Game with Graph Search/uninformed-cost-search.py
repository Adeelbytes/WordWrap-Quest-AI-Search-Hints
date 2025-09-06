import math
from math import inf

class Node:
    def __init__(self, status, parent, action, pCost):
        self.status = status # string
        self.parent = parent # string
        self.action = action # list
        self.pCost = pCost # integer/number

graph = {
    'A': Node('A', None, [('B', 6), ('C', 9), ('E', 1)], 0),
    'B': Node('B', None, [('A', 6), ('E', 4), ('D', 3), ('H', 7)], 0),
    'C': Node('C', None, [('A', 9), ('F', 2), ('G', 3), ('I', 4)], 0),
    'D': Node('D', None, [('B', 3), ('E', 5), ('F', 7), ('J', 8)], 0),
    'E': Node('E', None, [('B', 4), ('A', 1), ('D', 5), ('F', 6), ('K', 2)], 0),
    'F': Node('F', None, [('C', 2), ('E', 6), ('D', 7), ('L', 3)], 0),
    'G': Node('G', None, [('C', 3), ('M', 5)], 0),
    'H': Node('H', None, [('B', 7), ('N', 4)], 0),
    'I': Node('I', None, [('C', 4), ('O', 6)], 0),
    'J': Node('J', None, [('D', 8), ('P', 7)], 0),
    'K': Node('K', None, [('E', 2), ('Q', 3)], 0),
    'L': Node('L', None, [('F', 3), ('R', 4)], 0),
    'M': Node('M', None, [('G', 5), ('S', 6)], 0),
    'N': Node('N', None, [('H', 4), ('T', 7)], 0),
    'O': Node('O', None, [('I', 6), ('U', 8)], 0),
    'P': Node('P', None, [('J', 7), ('V', 5)], 0),
    'Q': Node('Q', None, [('K', 3), ('W', 4)], 0),
    'R': Node('R', None, [('L', 4), ('X', 5)], 0),
    'S': Node('S', None, [('M', 6), ('Y', 7)], 0),
    'T': Node('T', None, [('N', 7), ('Z', 8)], 0),
    'U': Node('U', None, [('O', 8)], 0),
    'V': Node('V', None, [('P', 5)], 0),
    'W': Node('W', None, [('Q', 4)], 0),
    'X': Node('X', None, [('R', 5)], 0),
    'Y': Node('Y', None, [('S', 7)], 0),
    'Z': Node('Z', None, [('T', 8)], 0)
}

def returnMinimum(fringe_dict):
    minVal = inf
    node = ''
    for key, value in fringe_dict.items():
        if minVal > value[1]:
            minVal = value[1]
            node = key
    
    return node

def UCS(problem, initialNode, finalNode):
    initial = initialNode
    destination = finalNode

    frontier = {
        initial : (None, 0)
    }
    explored = []

    while (len(frontier) != 0):
        temp_node = returnMinimum(frontier)
        print('Processing node with status: ', temp_node, ', parent: ', graph[temp_node].parent, ', and pCost: ', graph[temp_node].pCost)
        if temp_node == destination:
            return temp_node
        explored.append(temp_node)
        del frontier[temp_node]

        for child in graph[temp_node].action:
            if child[0] not in explored:
                if child[0] not in frontier:
                    # update frontier
                    graph[child[0]].parent = temp_node
                    graph[child[0]].pCost = graph[temp_node].pCost + child[1]
                    frontier[child[0]] = (graph[child[0]].parent, graph[child[0]].pCost)
                else:
                    if child[1] + graph[temp_node].pCost < frontier[child[0]][1]:
                        # udpate frontier values
                        frontier[child[0]] = (temp_node, child[1] + graph[temp_node].pCost)
                        graph[child[0]].parent = temp_node
                        graph[child[0]].pCost = child[1] + graph[temp_node].pCost
                    else:
                        graph[child[0]].parent = frontier[child[0]][0]
                        graph[child[0]].pCost = frontier[child[0]][1]

def actionSequence(graph, goal):
    status_list = []
    while (graph[goal].status != None):
        print('Inserting node with status: ', graph[goal].status)
        status_list.append(graph[goal].status)

        if graph[goal].parent:
            goal = graph[goal].parent
        else:
            break

    print('Status List: ', status_list)
    status_list.reverse()
    return status_list

def main():
    final = UCS(graph, 'A', 'Z')
    final_sequence = actionSequence(graph, final)
    print(final_sequence)

main()