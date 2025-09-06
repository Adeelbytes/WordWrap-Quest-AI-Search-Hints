import random

class Node:
    def __init__(self, value, children=None):
        if children is None:
            children = []
        self.value = value
        self.children = children

    def getValue(self):
        return self.value
    
    def getChildren(self):
        return self.children
    

class Queue:
    def __init__(self):
        self.storage = []

    def push(self, value):
        self.storage.append(value)

    def pop(self):
        if not self.storage:
            return None
        return self.storage.pop(0)
    
    def getQueue(self):
        if self.storage is None:
            return []
        else:
            return self.storage

class Graph:
    def __init__(self, nodes=None):
        if nodes is None:
            nodes = []
        self.nodes = nodes

    def display(self):
        if (self.nodes is None) or (self.nodes == []):
            return
        
        for node in self.nodes:
            children = [child.getValue() for child in node.getChildren()]
            print('Value: ', node.getValue(), ', Children: ', children)

def search(root, destination):
    frontier = Queue()
    explored = set()  # Use a set for explored nodes

    # add first root node in frontier
    frontier.push(root)

    while frontier.getQueue():  # Check if frontier is not empty

        # extract from queue
        value = frontier.pop()

        # perform goal test
        if value.getValue() == destination.getValue():
            print("Found ya")
            return True

        # add to explored set
        explored.add(value)

        # extract child nodes
        children = value.getChildren()

        # children in frontier
        for child in children:
            if child not in explored and child not in frontier.getQueue():
                frontier.push(child)

    print("Couldn't found ya")
    return False


nodes = [Node(i) for i in range(5)]

# Form a graph by setting children
nodes[0].children = [nodes[1], nodes[2]]
nodes[1].children = [nodes[3]]
nodes[2].children = [nodes[3], nodes[4]]
nodes[3].children = [nodes[4]]

graph = Graph(nodes)

graph.display()

search(nodes[0], nodes[4])