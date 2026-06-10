"""
Doubly linked list used by LRUCache.

The list uses dummy head and tail nodes to simplify insertions and removals.

Order:
    head <-> least recently used <-> ... <-> most recently used <-> tail

Internal attributes:
    head: dummy node before the least recently used node
    tail: dummy node after the most recently used node

Methods:
    remove(node):
        Removes an existing node from the linked list.

    add_to_most_recent(node):
        Inserts a node before the dummy tail, marking it as most recently used.

    move_to_most_recent(node):
        Moves an existing node to the most recently used position.

    remove_least_recent():
        Removes and returns the least recently used node.
        Returns None if the list is empty.

    to_list():
        Converts the linked list into a list of [key, value] pairs
        from least recently used to most recently used.

Dependencies:
    Node from node.py
"""
from src.node import Node

class DoublyLinkedList:
    def __init__(self):
        self.head = Node()
        self.tail = Node()
        
        self.head.next = self.tail
        self.tail.prev = self.head
    
    def remove(self,node):
        prev_node = node.prev
        next_node = node.next

        prev_node.next = next_node
        next_node.prev = prev_node

        node.prev = None
        node.next = None
    
    def add_to_most_recent(self, node):
        prev_node = self.tail.prev
        prev_node.next = node
        node.next = self.tail
        node.prev = prev_node
        self.tail.prev = node

    def move_to_most_recent(self, node):
        self.remove(node)
        self.add_to_most_recent(node)

    def remove_least_recent(self) -> Node|None:
        if self.head.next != self.tail:
            node_to_be_removed = self.head.next
            self.remove(node_to_be_removed)
            return node_to_be_removed
        else:
            return None
    
    def to_list(self):
        node_list = []
        node = self.head.next
        while node != self.tail:
            node_list.append([node.key,node.value])
            node = node.next
        return node_list
