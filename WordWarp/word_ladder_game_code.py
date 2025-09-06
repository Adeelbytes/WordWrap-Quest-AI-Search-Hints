import json
import random

easy_word_pool = ["cat", "dog", "sun", "run", "big", "red", "top", "new", "old", "fox", "air", "sea", "eat", "ice", "bed"]
advance_word_pool = ["grail", "swift", "blend", "crust", "flume", "stone", "spire", "trove", "money", "yield", "brave", "clone", "drift", "evade", "flair"]
mode_global = ''
limit = False


with open('words_dictionary.json', 'r') as dict_file:
    words = json.load(dict_file)

class Node:
    def __init__(self, status, action, parent, pCost, hCost = 0):
        self.status = status
        self.action = action
        self.parent = parent
        self.pCost = pCost
        self.hCost = 0
        self.fCost = self.pCost + self.hCost

    def __lt__(self, other):
        return self.fCost < other.fCost

def find_actions(node_status):
    actions = []
    for i, letter in enumerate(node_status):
        slice_front = node_status[:i]
        slice_back = node_status[i+1:]
        for new_letter in 'abcdefghijklmnopqrstuvwxyz':
            if new_letter != letter:
                new_status = slice_front + new_letter + slice_back
                if (new_status in words):
                    actions.append(new_status)
    return actions

def print_path(node):

    path = []

    while node is not None:
        path.append(node.status)
        node = node.parent

    path_str = ""
    for i in range(len(path)):
        path_str += path[i]
        if i != len(path) - 1:
            path_str += " <-- "
    
    print(path_str)

def print_next(node):
    while node is not None:
        if node.parent == current_node:
            print(node.status)
        node = node.parent

def ucs(root_node, goal):
    frontier = {}
    frontier[root_node.status] = (None, root_node.pCost, root_node)
    
    explored = []
    
    while frontier:
        current_status = min(frontier.items(), key=lambda x: x[1][1])[0]  # problematic code
        parent, current_cost, current_node = frontier[current_status]
        del frontier[current_status]
        
        if current_node.status == goal:
            return current_node
        
        explored.append(current_node.status)
        
        for action in find_actions(current_node.status):
            new_cost = current_node.pCost + 1
            
            if action not in frontier and action not in explored:
                child_node = Node(action, find_actions(action), current_node, new_cost)
                frontier[action] = (current_node.status, new_cost, child_node)
            
            elif action in frontier:
                if frontier[action][1] < new_cost:
                    pass
                else:
                    child_node = Node(action, find_actions(action), current_node, new_cost)
                    frontier[action] = (current_node.status, new_cost, child_node)
    
    return None

def heuristic(node_status, goal):
    hCount = 0

    for i in node_status:
        for j in goal:
            if i != j:
                hCount += 1

    return hCount
    
def astar(root_node, goal):
    
    frontier = dict()
    frontier[root_node.status] = (None, root_node.pCost + heuristic(root_node.status, goal), root_node)
    
    explored = dict()
    
    while frontier:
        current_status = min(frontier.items(), key=lambda x: x[1][1])[0]
        parent, current_fCost, current_node = frontier[current_status]
        del frontier[current_status]
        
        if current_node.status == goal:
            return current_node
        
        current_gCost = current_node.pCost
        current_hCost = heuristic(current_node.status, goal)
        explored[current_node.status] = (current_node.parent.status if current_node.parent else None, 
                                         current_gCost + current_hCost)
        
        for action in find_actions(current_node.status):
            new_gCost = current_node.pCost + 1
            new_hCost = heuristic(action, goal)
            new_fCost = new_gCost + new_hCost
            
            if action in explored:
                
                if ((explored[action][0] == current_node.status) or 
                    (action == root_node.status) or 
                    (explored[action][1] <= new_fCost)):
                    continue
            
            if action not in frontier:
                child_node = Node(action, find_actions(action), current_node, new_gCost, new_hCost)
                frontier[action] = (current_node.status, new_fCost, child_node)
            
            else:
                parent, existing_fCost, existing_node = frontier[action]
                
                if existing_fCost < new_fCost:
                    pass  # Keep existing entry
                else:
                    child_node = Node(action, find_actions(action), current_node, new_gCost, new_hCost)
                    frontier[action] = (current_node.status, new_fCost, child_node)
    
    return None

def bfs(root_node, goal):
    # Initialize frontier as a dictionary
    frontier = {}
    frontier[root_node.status] = (None, 0, root_node)  # (parent, level, node object)
    
    # Initialize explored as a list
    explored = []
    
    # Process nodes in FIFO order
    while frontier:
        # Get the first added node (FIFO behavior)
        current_nodes = list(frontier.keys())
        current_status = current_nodes[0]  # Get first item for BFS
        parent, level, current_node = frontier[current_status]
        del frontier[current_status]
        
        # print('Processing ', current_status)
        
        # Check if goal is reached
        if current_status == goal:
            return current_node
        
        # Add to explored
        explored.append(current_status)
        
        # Explore child nodes
        for action in find_actions(current_status):
            if action not in explored and action not in frontier:
                child_node = Node(action, find_actions(action), current_node, current_node.pCost + 1)
                frontier[action] = (current_status, level + 1, child_node)
    
    return None

print("=====================================")
print("  🎉 Welcome to the Word Ladder Game! 🎉  ")
print("=====================================")
print("📜 In this game, you will transform the initial word into the goal word 🏆")
print("✏️ Change one letter at a time, ensuring each step is a valid word 📖")
print("💡 Think strategically and find the best path to victory! 🚀")
print("🎯 Good luck and have fun! 😃")
print("=====================================\n\n")


# user game mode - NOTE! Redundant code / code smells
while True:

    print('\n🌟----------------------------------SELECT GAME DIFFICULTY MODE----------------------------------🌟\n')

    mode_choice = input('🎭 multi - Multiplayer Mode\n🎮 single - Single Player Mode\n🕹️ Select mode: ')

    mode_global = mode_choice

    if mode_choice == 'multi':

        print('\n🎯----------------------------------SELECT LEVEL----------------------------------🎯\n')
        
        multiuser_level_choice = input('\n🟢 1 - Easy Pezy 😃\n🔵 2 - Advance 💡\n⚙️ 3 - Custom ✏️\n🔽 Enter choice: ')

        if multiuser_level_choice == '1':
            initial_word_index = random.randint(0, 14)
            initial_word = easy_word_pool[initial_word_index]
            Initial_Node = Node(initial_word, find_actions(initial_word), None, 0)
            print("\n🟢 Initial word for easy level: ", initial_word)

            while True:
                final_word_index = random.randint(0, 14)
                if final_word_index == initial_word_index:
                    continue
                final_word = easy_word_pool[final_word_index]
                print('🏁 Final word for easy level: ', final_word)
                break

            goal = final_word

        elif multiuser_level_choice == '2':
            initial_word_index = random.randint(0, 14)
            initial_word = advance_word_pool[initial_word_index]
            Initial_Node = Node(initial_word, find_actions(initial_word), None, 0)
            print("\n🔵 Initial word for advance level: ", initial_word)

            while True:
                final_word_index = random.randint(0, 14)
                if final_word_index == initial_word_index:
                    continue
                final_word = advance_word_pool[final_word_index]
                print('🏁 Final word for advance level: ', final_word)
                break

            goal = final_word

        elif multiuser_level_choice == '3':
            while True:
                intial_word = input("\n📝 Enter initial word: ")
                if intial_word in words:
                    Initial_Node = Node(intial_word, find_actions(intial_word), None, 0)
                    print("✅ Initial word is valid")
                    break
                else:
                    print('❌ Choose another valid word please')
                
            while True:
                goal = input("🎯 Enter the GOAL (word): ")
                if goal in words and len(goal) == len(intial_word):
                    print("✅ Destination word is valid")
                    break
                else:
                    print("❌ Choose another valid word please")

            limit = True
            print('\n⚠️----------------------------------CAUTION----------------------------------⚠️\n')
            print('🚧 You are limited to only 10 moves 🥴\n')

    elif mode_choice == 'single':

        print('\n🎯----------------------------------SELECT LEVEL----------------------------------🎯\n')
        
        single_level_choice = input('\n🟢 1 - Easy Pezy 😃\n🔵 2 - Advance 💡\n⚙️ 3 - Custom ✏️\n🔽 Enter choice: ')

        if single_level_choice == '1':
            initial_word_index = random.randint(0, 14)
            initial_word = easy_word_pool[initial_word_index]
            Initial_Node = Node(initial_word, find_actions(initial_word), None, 0)
            print("\n🟢 Initial word for easy level: ", initial_word)

            while True:
                final_word_index = random.randint(0, 14)
                if final_word_index == initial_word_index:
                    continue
                final_word = easy_word_pool[final_word_index]
                print('🏁 Final word for easy level: ', final_word)
                break

            goal = final_word

        elif single_level_choice == '2':
            initial_word_index = random.randint(0, 14)
            initial_word = advance_word_pool[initial_word_index]
            Initial_Node = Node(initial_word, find_actions(initial_word), None, 0)
            print("\n🔵 Initial word for advance level: ", initial_word)

            while True:
                final_word_index = random.randint(0, 14)
                if final_word_index == initial_word_index:
                    continue
                final_word = advance_word_pool[final_word_index]
                print('🏁 Final word for advance level: ', final_word)
                break

            goal = final_word

        elif single_level_choice == '3':
            while True:
                intial_word = input("\n📝 Enter initial word: ")
                if intial_word in words:
                    Initial_Node = Node(intial_word, find_actions(intial_word), None, 0)
                    print("✅ Initial word is valid")
                    break
                else:
                    print('❌ Choose another valid word please')
                
            while True:
                goal = input("🎯 Enter the GOAL (word): ")
                if goal in words and len(goal) == len(intial_word):
                    print("✅ Destination word is valid")
                    break
                else:
                    print("❌ Choose another valid word please")

            limit = True
            print('\n⚠️----------------------------------CAUTION----------------------------------⚠️\n')
            print('🚧 You are limited to only 10 moves 🥴\n')

    else:
        print('\n❌ Invalid selection! Please try again. ❌\n')
        continue

    break


current_node = Initial_Node

# single user game logic
if mode_global == 'single':
    score = 0
    limit_count = 10

    print('\n----------------------------------🎮 SINGLE MODE 🎮----------------------------------\n')

    while (current_node.status != goal):
        while True:

            print(f"\n🏆 Score: {score}")
            if limit:
                print(f'❤️ Lives Remaining: {limit_count}')
                if limit_count == 0:
                    print("💀 You Lost! Better luck next time! 🎭")
                    exit()

            action = input("📜 Reserved Commands:\n❌ _exit - Quit game\n💡 _hint - Get a hint\n🔍 _show - Show current word\n👉 Enter action: ")

            if action in current_node.action:
                current_node = Node(action, find_actions(action), current_node, current_node.pCost + 1)
                print_path(current_node)
                score += 50
                limit_count -= 1
                break

            elif action == '_exit':
                print("👋 Exiting the game. See you next time! 🚪")
                exit()

            elif action == '_hint':
                algo_choice = input("\n🤖 Hint Algorithms:\n🔍 BFS (b)\n🧮 UCS (u)\n⭐ A* (a)\n👉 Select algorithm for hint: ").lower()

                if algo_choice == 'b':
                    final_node = bfs(current_node, goal)

                elif algo_choice == 'u':
                    final_node = ucs(current_node, goal)

                elif algo_choice == 'a':
                    final_node = astar(current_node, goal)

                else:
                    print("⚠️ Invalid choice! Please select 'b' for BFS, 'u' for UCS, or 'a' for A*.")
                    continue

                if final_node:
                    while True:
                        pattern_choice = input('📜 Path Options:\n🛤 full - Print full path\n➡ next - Print next sequence node\n👉 Enter your choice: ')
                        
                        if pattern_choice == 'full':
                            print_path(final_node)
                            score -= 500
                            break
                        elif pattern_choice == 'next':
                            print_next(final_node)
                            score -= 100
                            break
                        else:
                            print('⚠️ Error! Please select a valid command!')

                else:
                    print("🚫 No valid path found.")

            elif action == '_show':
                print(f"🔍 Current word: {current_node.status}\n")

            else:
                print("❌ WORD DOESN'T EXIST IN DICTIONARY! Please choose another valid action.")
                score -= 10
                limit_count -= 1


elif mode_global == 'multi':

    print('\n----------------------------------🎮 MULTIPLAYER MODE 🎮----------------------------------\n')

    usr1 = input('👤 Enter player 1 username: ')
    usr2 = input('👤 Enter player 2 username: ')
    player1_score = 0
    player2_score = 0
    limit_count = 10

    for i in range(2):
        usr_score = 0

        if i == 0:
            print(f'\n---------------------------------- 🏆 {usr1}\'s TURN! 🏆 ----------------------------------\n')
        else:
            print(f'\n---------------------------------- 🏆 {usr2}\'s TURN! 🏆 ----------------------------------\n')
            print()
            Initial_Node = Node(initial_word, find_actions(initial_word), None, 0)
            print("📜 Initial word for easy level: ", initial_word)
            current_node = Initial_Node

        while current_node.status != goal:
            while True:

                print(f'\n🏆 Score: {usr_score}')
                if limit:
                    print(f'❤️ Lives Remaining: {limit_count}')
                    if limit_count == 0:
                        print("💀 You Lost! Better luck next time! 🎭")
                        exit()

                action = input("📜 Reserved Commands:\n❌ _exit - Quit game\n💡 _hint - Get a hint\n🔍 _show - Show current word\n👉 Enter action: ")

                if action in current_node.action:
                    current_node = Node(action, find_actions(action), current_node, current_node.pCost + 1)
                    print_path(current_node)

                    usr_score += 50  # ✅ Correct answer, gain points!
                    limit_count -= 1
                    break

                elif action == '_exit':
                    print("👋 Exiting the game. See you next time! 🚪")
                    exit()

                elif action == '_hint':
                    algo_choice = input("\n🤖 Hint Algorithms:\n🔍 BFS (b)\n🧮 UCS (u)\n⭐ A* (a)\n👉 Select algorithm for hint: ").lower()

                    if algo_choice == 'b':
                        final_node = bfs(current_node, goal)

                    elif algo_choice == 'u':
                        final_node = ucs(current_node, goal)

                    elif algo_choice == 'a':
                        final_node = astar(current_node, goal)

                    else:
                        print("⚠️ Invalid choice! Please select 'b' for BFS, 'u' for UCS, or 'a' for A*.")
                        continue

                    if final_node:
                        while True:
                            pattern_choice = input('📜 Path Options:\n🛤 full - Print full path\n➡ next - Print next sequence node\n👉 Enter your choice: ')
                            
                            if pattern_choice == 'full':
                                print_path(final_node)
                                usr_score -= 500  # ❌ Massive penalty!
                                break
                            elif pattern_choice == 'next':
                                print_next(final_node)
                                usr_score -= 100  # ❌ Not-so-massive penalty!
                                break
                            else:
                                print('⚠️ Error! Please select a valid command!')

                    else:
                        print("🚫 No valid path found.")

                elif action == '_show':
                    print(f"🏆 Score: {usr_score}")
                    print(f"🔍 Current word: {current_node.status}\n")

                else:
                    print("❌ WORD DOESN'T EXIST IN DICTIONARY! Please choose another valid action.")
                    limit_count -= 1

        if i == 0:
            player1_score = usr_score
        else:
            player2_score = usr_score

    # 🏆 Determine the winner!
    if player1_score > player2_score:
        print(f"🎉 {usr1} WON with a score of {player1_score}! 🎊")
    elif player1_score < player2_score:
        print(f"🎉 {usr2} WON with a score of {player2_score}! 🎊")
    else:
        print("🤯 How did you manage to tie?! 🤔")

