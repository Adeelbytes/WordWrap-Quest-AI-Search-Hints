import json
from collections import deque

with open('words_dictionary.json', 'r') as dict_file:
    words = json.load(dict_file)

goal = 'stone'
score = 0

class Node:
    def __init__(self, status, parent, pCost):
        self.status = status
        self.parent = parent
        self.pCost = pCost
        self.hCost = 0
        self.fCost = self.pCost + self.hCost
        self.actions = find_actions(status)  # Store actions at creation

def find_actions(node_status):
    actions = []
    for i, letter in enumerate(node_status):
        slice_front = node_status[:i]
        slice_back = node_status[i+1:]
        for new_letter in 'abcdefghijklmnopqrstuvwxyz':
            if new_letter != letter:
                new_status = slice_front + new_letter + slice_back
                if new_status in words:
                    actions.append(new_status)
    return actions

def print_path(node):
    path = []
    while node is not None:
        path.append(node.status)
        node = node.parent
    for status in reversed(path):
        print(status)

def bfs(root_node, goal):
    frontier = deque([root_node])
    explored = set()

    while frontier:
        current_node = frontier.popleft()
        print('Processing:', current_node.status)

        if current_node.status == goal:
            return current_node  # Return the goal node

        explored.add(current_node.status)

        for action in current_node.actions:
            if action not in explored and not any(n.status == action for n in frontier):
                child_node = Node(action, current_node, current_node.pCost + 1)
                frontier.append(child_node)

    return None  # No path found

# Get initial word from user
while True:
    initial_word = input("Enter initial word: ")
    if initial_word in words:
        initial_node = Node(initial_word, None, 0)
        print("Initial word is valid")
        break
    else:
        print("Choose another valid word, please")

current_node = initial_node

while current_node.status != goal:
    while True:
        print("Your score is", score)
        if score <= -10:
            print("You lost!")
            exit()

        action = input("Enter action (Press *h* for hint, *exit* to quit): ")

        if action in current_node.actions:
            current_node = Node(action, current_node, current_node.pCost + 1)
            print_path(current_node)
            score -= 1
            break
        elif action == 'exit':
            exit()
        elif action == 'h':
            hint_node = bfs(current_node, goal)
            if hint_node:
                print("Hint path:")
                print_path(hint_node)
            else:
                print("No path found to goal.")
        else:
            print("Invalid action. Choose another.")
            score -= 2  # Penalize only when a wrong attempt is made
