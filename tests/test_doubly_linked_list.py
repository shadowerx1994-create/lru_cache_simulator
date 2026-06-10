from src.node import Node
from src.doubly_linked_list import DoublyLinkedList


def test_add_to_most_recent():
    """
    Test: Tests method add_to_most_recent
    Procedure: create 2 nodes and add into a doubly linked list
    Expected Results: dll.to_list returns the two nodes
    """
    dll = DoublyLinkedList()

    node1 = Node(1, 10)
    node2 = Node(2, 20)

    dll.add_to_most_recent(node1)
    dll.add_to_most_recent(node2)

    assert dll.to_list() == [[1, 10], [2, 20]]


def test_move_to_most_recent():
    """
    Test: Tests method move_to_most_recent
    Procedure: create 3 nodes and add into a doubly linked list. Move the first node with move_to_most_recent
    Expected Results: dll.to_list returns the three nodes in order of 2,3,1
    """
    dll = DoublyLinkedList()

    node1 = Node(1, 10)
    node2 = Node(2, 20)
    node3 = Node(3, 30)

    dll.add_to_most_recent(node1)
    dll.add_to_most_recent(node2)
    dll.add_to_most_recent(node3)

    dll.move_to_most_recent(node1)

    assert dll.to_list() == [[2, 20], [3, 30], [1, 10]]


def test_remove_least_recent():
    """
    Test: Tests method remove_least_recent
    Procedure: create 2 nodes and add into a doubly linked list. call remove_least_recent
    Expected Results: remove_least_recent returns node 1. to_list() returns node 2 in its list
    """
    dll = DoublyLinkedList()

    node1 = Node(1, 10)
    node2 = Node(2, 20)

    dll.add_to_most_recent(node1)
    dll.add_to_most_recent(node2)

    removed = dll.remove_least_recent()

    assert removed.key == 1
    assert removed.value == 10
    assert dll.to_list() == [[2, 20]]



def test_remove_least_recent_empty_list():
    """
    Test: Tests method remove_least_recent
    Procedure: calls remove_least_recent with no nodes present in doubly linked list
    Expected Results: dll.remove_least_recent returns None, and dll_to_list returns an empty list
    """
    dll = DoublyLinkedList()

    removed = dll.remove_least_recent()

    assert removed is None
    assert dll.to_list() == []