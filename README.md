# LRU Cache Simulator

## Overview

This project implements an LRU (Least Recently Used) cache simulator in Python.

The cache supports the following operations:

- `put`
- `get`
- `delete`
- `status`

The implementation uses a custom doubly linked list and a hash map instead of Python's built-in `OrderedDict`.

This project was built as a software design and data structure practice exercise, with a focus on state management, clean separation of responsibilities, and unit testing.

---

## Problem Statement

An LRU cache stores key-value pairs up to a fixed capacity.

When the cache exceeds its capacity, the least recently used item is evicted.

A key becomes recently used when:

- it is retrieved successfully with `get`
- it is inserted with `put`
- it is updated with `put`

The cache must maintain the correct usage order after every operation.

---

## Supported Operations

### `put(key, value)`

Adds or updates a key-value pair.

Rules:

- If the key already exists, update its value and mark it as most recently used.
- If the key does not exist, insert it as most recently used.
- If the cache exceeds capacity, evict the least recently used key.

### `get(key)`

Retrieves the value for a key.

Rules:

- If the key exists, return its value and mark it as most recently used.
- If the key does not exist, return `-1`.

### `delete(key)`

Deletes a key from the cache.

Rules:

- If the key exists, remove it from both the hash map and linked list.
- If the key does not exist, ignore the operation.

### `status()`

Returns the current cache contents from least recently used to most recently used.

Example:

```python
[["A", 10], ["B", 20], ["C", 30]]
```

This means:

```text
A = least recently used
C = most recently used
```

---

## Design

The cache uses two main data structures:

### 1. Hash Map

```python
key -> Node
```

The hash map allows O(1) lookup of cache entries by key.

This is used by:

- `get`
- `put`
- `delete`

### 2. Doubly Linked List

The doubly linked list stores cache entries in usage order:

```text
head <-> least recently used <-> ... <-> most recently used <-> tail
```

The linked list uses dummy `head` and `tail` nodes to simplify insertion and removal.

Important invariants:

- `head.next` points to the least recently used node.
- `tail.prev` points to the most recently used node.
- Real cache nodes are always stored between `head` and `tail`.

---

## Why Hash Map + Doubly Linked List?

An LRU cache needs to do two things efficiently:

1. Look up a key quickly.
2. Move an accessed key to the most recently used position quickly.

A hash map gives O(1) lookup.

A doubly linked list gives O(1) removal and insertion when the node reference is already known.

Together, they allow efficient LRU behavior.

---

## Why Not Use a Queue or Deque?

A queue or deque can efficiently add or remove items from the ends.

However, an LRU cache needs to move an arbitrary accessed key from the middle of the order to the most recently used position.

Removing an arbitrary item from a deque is O(n).

Using a hash map plus a doubly linked list avoids this problem.

---

## Complexity

| Operation | Time Complexity | Explanation |
|---|---:|---|
| `get` | O(1) | Hash map lookup + linked list move |
| `put` | O(1) | Hash map insert/update + linked list insert/move |
| `delete` | O(1) | Hash map lookup + linked list removal |
| `status` | O(n) | Walk through the linked list |

---

## Project Structure

```text
src/
    node.py
    doubly_linked_list.py
    lru_cache.py
    cache_simulator.py

tests/
    test_doubly_linked_list.py
    test_lru_cache.py
    test_cache_simulator.py

pytest.ini
requirements.txt
README.md
```

---

## Example Usage

```python
from src.cache_simulator import cache_simulator

operations = [
    ["put", "A", 10],
    ["put", "B", 20],
    ["status"],
    ["get", "A"],
    ["status"],
    ["put", "C", 30],
    ["get", "B"],
    ["status"],
]

print(cache_simulator(2, operations))
```

Expected output:

```python
[
    [["A", 10], ["B", 20]],
    10,
    [["B", 20], ["A", 10]],
    -1,
    [["A", 10], ["C", 30]]
]
```

---

## Running Tests

Install dependencies:

```bash
pip install -r requirements.txt
```

Run all tests:

```bash
python -m pytest -v
```

---

## What I Practiced

This project helped me practice:

- implementing a doubly linked list from scratch
- using a hash map and linked list together
- maintaining state consistency across multiple data structures
- handling cache eviction logic
- writing unit tests for stateful behavior
- separating code into small modules
- debugging Python package/import issues
- building a small project structure suitable for GitHub

---

## Notes

This project is intentionally implemented without using `OrderedDict` so that the internal mechanics of an LRU cache are explicit.

## Requirements

* Python 3.11+
* pytest

---

## License

This project is intended for learning and portfolio demonstration purposes.

You may add an open-source license such as the MIT License if you plan to make the repository public.

