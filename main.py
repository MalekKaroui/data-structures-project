from structures.stack import Stack
from structures.queue import Queue
from structures.binary_tree import BinaryTree
from structures.graph import Graph

def main():
    print("=== Data Structure Playground ===")
    while True:
        print("\nChoose a structure:")
        print("1. Stack")
        print("2. Queue")
        print("3. Binary Tree")
        print("4. Graph")
        print("5. Exit")
        choice = input("Enter your choice: ")

        if choice == "1":
            stack_menu()
        elif choice == "2":
            queue_menu()
        elif choice == "3":
            tree_menu()
        elif choice == "4":
            graph_menu()
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")

# ---------------- STACK MENU ----------------
def stack_menu():
    s = Stack()
    while True:
        print("\nStack Operations: push, pop, peek, size, exit")
        op = input("Operation: ").lower()
        if op == "push":
            val = input("Value to push: ")
            s.push(val)
        elif op == "pop":
            print("Popped:", s.pop())
        elif op == "peek":
            print("Top element:", s.peek())
        elif op == "size":
            print("Size:", s.size())
        elif op == "exit":
            break
        else:
            print("Invalid operation.")

# ---------------- QUEUE MENU ----------------
def queue_menu():
    q = Queue()
    while True:
        print("\nQueue Operations: enqueue, dequeue, size, exit")
        op = input("Operation: ").lower()
        if op == "enqueue":
            val = input("Value to enqueue: ")
            q.enqueue(val)
        elif op == "dequeue":
            print("Dequeued:", q.dequeue())
        elif op == "size":
            print("Size:", q.size())
        elif op == "exit":
            break
        else:
            print("Invalid operation.")

# ---------------- TREE MENU ----------------
def tree_menu():
    tree = BinaryTree()
    while True:
        print("\nBinary Tree Operations: insert, inorder, exit")
        op = input("Operation: ").lower()
        if op == "insert":
            val = int(input("Value to insert: "))
            tree.insert(val)
        elif op == "inorder":
            print("Inorder traversal:", end=" ")
            tree.inorder(tree.root)
            print()
        elif op == "exit":
            break
        else:
            print("Invalid operation.")

# ---------------- GRAPH MENU ----------------
def graph_menu():
    g = Graph()
    print("\nGraph initialized.")
    while True:
        print("\nGraph Operations: add_vertex, add_edge, display, exit")
        op = input("Operation: ").lower()
        if op == "add_vertex":
            v = input("Vertex name: ")
            g.add_vertex(v)
        elif op == "add_edge":
            v1 = input("Vertex 1: ")
            v2 = input("Vertex 2: ")
            g.add_edge(v1, v2)
        elif op == "display":
            g.display()
        elif op == "exit":
            break
        else:
            print("Invalid operation.")

if __name__ == "__main__":
    main()

