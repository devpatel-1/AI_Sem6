
class Node:
    def __init__(self, node_name, parent_node=None):
        self.name = node_name
        self.parent = parent_node
        self.children = []

    def addChildNode(self, node):
        self.children.append(node)

    def __str__(self):
        return self.name


class Tree:
    def __init__(self, root_name):
        self.root = Node(root_name)

    def createNode(self, node_name, parent_node):
        node = Node(node_name, parent_node)
        parent_node.addChildNode(node)
        return node


def bfs_search(searchValue, fullTree):

    queue = []
    queue.append(fullTree.root)

    solutionNode = None

    while queue:

        tempNode = queue.pop(0)

        if tempNode.name == searchValue:
            solutionNode = tempNode
            break

        queue.extend(tempNode.children)

    return solutionNode


def drawPath(solNode):

    path = []
    tempNode = solNode

    while tempNode is not None:
        path.append(tempNode.name)
        tempNode = tempNode.parent

    path.reverse()

    print("Path:", "->".join(path))
    print("Path Cost:", len(path) - 1)


# Creating Tree

fullTree = Tree("Amit")
create = fullTree.createNode

# Level 1
Rahul = create("Rahul", fullTree.root)
Priya = create("Priya", fullTree.root)

# Level 2
Sanjay = create("Sanjay", Rahul)
Ravi = create("Ravi", Rahul)

Nisha = create("Nisha", Priya)
Claire = create("Claire", Priya)

# Level 3
Deepak = create("Deepak", Sanjay)
Raj = create("Raj", Sanjay)
Suresh = create("Suresh", Sanjay)

Lisa = create("Lisa", Nisha)
Eric = create("Eric", Claire)

# Level 4
Vinay = create("Vinay", Deepak)
Akash = create("Akash", Deepak)

Gaurav = create("Gaurav", Raj)
Meena = create("Meena", Suresh)

Sam = create("Sam", Lisa)
John = create("John", Lisa)

# Level 5
Ankit = create("Ankit", Vinay)
Harsh = create("Harsh", Vinay)

Aditya = create("Aditya", Gaurav)
Sneha = create("Sneha", Gaurav)
Alice = create("Alice", Gaurav)

Reena = create("Reena", Meena)

# Level 6
Abhishek = create("Abhishek", Ankit)

Puneet = create("Puneet", Harsh)
Vikas = create("Vikas", Harsh)
Varun = create("Varun", Harsh)

Anjali = create("Anjali", Sneha)
Arjun = create("Arjun", Sneha)

Carol = create("Carol", Alice)
Dave = create("Dave", Alice)

# Level 7
Rohan = create("Rohan", Abhishek)
Ajay = create("Ajay", Abhishek)

Nidhi = create("Nidhi", Anjali)

Sachin = create("Sachin", Arjun)
Sumit = create("Sumit", Arjun)

# Level 8
Aruna = create("Aruna", Rohan)
Ramji = create("Ramji", Rohan)

Virat = create("Virat", Ajay)
Isha = create("Isha", Ajay)

Prem = create("Prem", Nidhi)
Lina = create("Lina", Nidhi)


# BFS Search

searchValue = "Prem"

solutionNode = bfs_search(searchValue, fullTree)

if solutionNode is not None:
    print("Search Element Found:", searchValue)
    drawPath(solutionNode)
else:
    print("Search Element Not Found")

print("Enrollment Number: 24012011080")
