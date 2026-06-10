"""
Node used by the doubly linked list for the LRU cache.

Each node stores a cache key-value pair and links to the previous
and next nodes in the list.

Dependencies:
    None

Arguments:
    key: cache key associated with this node
    value: cached value associated with this node

Internal Attributes:
    prev: previous node in the linked list
    next: next node in the linked list
"""

class Node:
    def __init__(self, key=0, value=0):
        self.key = key
        self.value = value
        self.prev = None
        self.next = None