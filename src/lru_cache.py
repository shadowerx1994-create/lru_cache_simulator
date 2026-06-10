"""
LRUCache

Arguments:
    capacity:
        the maximum capacity of the cache

Internal attributes:
    dll:
        The doubly linked list used to store the keys
    key_storage:
        The hash map used to map the key to the node.
    capacity:
        The maximum number of nodes that can be stored in the cache

Methods:
    get(key: str):
        retrieves the node stored within the dictionary from the doubly linked list
        returns the value stored within the node

    put(key: str, value:  int):
        updates the value of a node if node exists.
        if node does not exist, creates a new key-node pair
        if capacity is reached after creating key-node pair, delete the least recently used key

    delete(key: str):
        deletes the key-node pair from key_storage and removes it from dll

    status():
        returns the current cache contents from the least recently used to the most recently used.


Dependencies:
    Node from node.py
    DoublyLinkedList from doubly_linked_list.py

"""


from src.node import Node
from src.doubly_linked_list import DoublyLinkedList


class LRUCache:
    def __init__(self, capacity: int) -> None:
        if capacity <= 0:
            raise ValueError("capacity must be greater than 0")
        
        self.dll = DoublyLinkedList()
        self.key_storage: dict[str, Node] = {}
        self.capacity = capacity

    def get(self, key :str):
        if key in self.key_storage:
            self.dll.move_to_most_recent(self.key_storage[key])
            return self.key_storage[key].value
        else:
            return -1

    def put(self, key: str, value: int):
        if key in self.key_storage:
            self.key_storage[key].value = value
            self.dll.move_to_most_recent(self.key_storage[key])
        else:
            new_node = Node(key,value)
            self.key_storage[new_node.key] = new_node
            self.dll.add_to_most_recent(self.key_storage[key])
            if len(self.key_storage) > self.capacity:
                node = self.dll.remove_least_recent()
                self.key_storage.pop(node.key)


    def delete(self, key: str):
        if key in self.key_storage:
            node = self.key_storage[key]
            self.dll.remove(node)
            self.key_storage.pop(key)

    def status(self):
        return self.dll.to_list()