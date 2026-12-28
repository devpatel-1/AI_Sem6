
import time


# Class to represent a state (Node)
class Node:

    def __init__(self, x, y, parent=None, rule=None):
        self.x = x
        self.y = y
        self.parent = parent
        self.rule = rule


# Class to implement Water Jug operations
class water_jug:

    def __init__(self, jug1, jug2, goal):
        self.jug1 = jug1
        self.jug2 = jug2
        self.goal = goal

    # Check whether the goal is reached
    def is_goal(self, state):
        return state.x == self.goal

    # Apply all 8 rules and return valid next states
    def get_next_states(self, state):

        x = state.x
        y = state.y

        next_states = []

        # Rule 1: Fill 4-gallon (jug1)
        if x < self.jug1:
            next_states.append(
                Node(self.jug1, y, state, 1)
            )

        # Rule 2: Fill 3-gallon (jug2)
        if y < self.jug2:
            next_states.append(
                Node(x, self.jug2, state, 2)
            )

        # Rule 3: Empty jug1
        if x > 0:
            next_states.append(
                Node(0, y, state, 3)
            )

        # Rule 4: Empty jug2
        if y > 0:
            next_states.append(
                Node(x, 0, state, 4)
            )

        # Rule 5: Pour jug2 into jug1 until jug1 is full
        if y > 0 and x < self.jug1 and x + y >= self.jug1:
            next_states.append(
                Node(self.jug1, y - (self.jug1 - x), state, 5)
            )

        # Rule 6: Pour jug1 into jug2 until jug2 is full
        if x > 0 and y < self.jug2 and x + y >= self.jug2:
            next_states.append(
                Node(x - (self.jug2 - y), self.jug2, state, 6)
            )

        # Rule 7: Pour all water from jug2 into jug1
        if y > 0 and x < self.jug1 and x + y <= self.jug1:
            next_states.append(
                Node(x + y, 0, state, 7)
            )

        # Rule 8: Pour all water from jug1 into jug2
        if x > 0 and y < self.jug2 and x + y <= self.jug2:
            next_states.append(
                Node(0, x + y, state, 8)
            )

        return next_states

    # Manual approach
    def manual(self):

        current = Node(0, 0)
        path = [(current.x, current.y)]

        print("\nManual Water Jug Solution")
        print("Initial State:", (current.x, current.y))

        rules = {
            1: "Fill jug1",
            2: "Fill jug2",
            3: "Empty jug1",
            4: "Empty jug2",
            5: "Pour jug2 into jug1 until full",
            6: "Pour jug1 into jug2 until full",
            7: "Pour all water from jug2 into jug1",
            8: "Pour all water from jug1 into jug2"
        }

        start = time.perf_counter()

        while not self.is_goal(current):

            print("\nCurrent State:", (current.x, current.y))

            for number, description in rules.items():
                print(number, ".", description)

            choice = int(input("Enter rule number (0 to stop): "))

            if choice == 0:
                print("Manual execution stopped.")
                break

            if choice not in rules:
                print("Invalid rule number!")
                continue

            possible_states = self.get_next_states(current)

            next_node = None

            for node in possible_states:
                if node.rule == choice:
                    next_node = node
                    break

            if next_node is None:
                print("This rule cannot be applied to current state!")
                continue

            current = next_node
            path.append((current.x, current.y))

            print("Applied Rule:", choice)
            print("New State:", (current.x, current.y))

        end = time.perf_counter()

        print("\nManual Path:", path)

        if self.is_goal(current):
            print("Goal Reached!")
            print("Path Cost:", len(path) - 1)
        else:
            print("Goal not reached.")

        print("Execution Time:", (end - start) * 1000, "ms")


# Class to implement BFS algorithm
class bfs_algo:

    def __init__(self, jug_problem):
        self.jug_problem = jug_problem

    def solve(self):

        start_time = time.perf_counter()

        initial = Node(0, 0)

        # Queue for BFS
        queue = [initial]
        front = 0

        # Visited states
        visited = {(0, 0)}

        explored_nodes = 0

        while front < len(queue):

            current = queue[front]
            front += 1

            explored_nodes += 1

            # Check goal state
            if self.jug_problem.is_goal(current):

                end_time = time.perf_counter()

                # Reconstruct solution path
                path = []

                while current is not None:
                    path.append((current.x, current.y))
                    current = current.parent

                path.reverse()

                print("\nBFS Algorithm is running...")
                print("Solution found using BFS:")

                for state in path:
                    print(state)

                print("Path Cost:", len(path) - 1)
                print("Explored Nodes:", explored_nodes)

                print(
                    "Execution Time:",
                    (end_time - start_time) * 1000,
                    "ms"
                )

                print("Completeness: Yes")
                print("Optimality: Yes")

                return path

            # Generate next possible states
            next_states = self.jug_problem.get_next_states(current)

            for node in next_states:

                state = (node.x, node.y)

                if state not in visited:

                    visited.add(state)
                    queue.append(node)

        end_time = time.perf_counter()

        print("\nNo solution found!")
        print("Explored Nodes:", explored_nodes)
        print("Execution Time:", (end_time - start_time) * 1000, "ms")

        return None


# Main program
if __name__ == "__main__":

    print("Enrollment Number: 24012011080")
    print("WATER JUG PROBLEM")

    jug1 = int(input("Enter capacity of jug1: "))
    jug2 = int(input("Enter capacity of jug2: "))
    goal = int(input("Enter goal amount in jug1: "))

    if jug1 <= 0 or jug2 <= 0 or goal < 0 or goal > jug1:
        print("Invalid input!")
    else:

        problem = water_jug(jug1, jug2, goal)

        print("\n1. Manual Approach")
        print("2. Automatic Approach (BFS)")

        choice = int(input("Enter your choice: "))

        if choice == 1:
            problem.manual()

        elif choice == 2:
            algorithm = bfs_algo(problem)
            algorithm.solve()

        else:
            print("Invalid choice!")
