import pytest

from src.lru_cache import LRUCache

def test_init():
    """
    Test: Tests initialization of LRUCache
    Procedure: create a LRUCache object with capacity of 5
    Expected Results: LRUCache.capacity equals to 5
    """
    cache = LRUCache(5)
    assert cache.capacity == 5

def test_missing_key():
    """
    Test: Tests missing key feature of LRUCache
    Procedure: create a LRUCache object with capacity of 5 and get the key '5'
    Expected Results: cache.get returns -1
    """
    cache = LRUCache(5)
    result = cache.get('5')
    assert result == -1

def test_put_and_get():
    """
    Test: Tests put and get of LRUCache
    Procedure: create a LRUCache object with capacity of 5, puts the key '5' with value of 15, and get the key '5'
    Expected Results: cache.get returns 15
    """
    cache = LRUCache(5)
    cache.put('5',15)
    result = cache.get('5')
    assert result == 15

def test_get_updates_recency():
    """
    Test: Tests to verify that get updates recency
    Procedure: create a LRUCache object with capacity of 5, puts the key '5' with value of 15, then puts another key '6' with value of 13, and get the key '5'
    Expected Results: lru.status() returns the array with key '5' at the back of the array
    """
    cache = LRUCache(5)
    cache.put('5',15)
    cache.put('6',13)
    cache.get('5')
    assert cache.status() == [['6',13],['5',15]] 

def test_put_updates_recency():
    """
    Test: Tests to verify that put updates an existing key's value and its recency
    Procedure: create a LRUCache object with capacity of 5, puts the key '5' with value of 15, then puts another key '6' with value of 13, and put the key '5' with value of 20
    Expected Results: lru.status() returns [['6',13],['5',20]]
    """
    cache = LRUCache(5)
    cache.put('5',15)
    cache.put('6',13)
    cache.put('5',20)
    assert cache.status() == [['6',13],['5',20]]

def test_capacity_eviction():
    """
    Test: Tests to verify that LRUCache will not go beyond its capacity and will delete the least used key when it happens
    Procedure: create a LRUCache object with capacity of 1, puts the key '5' with value of 15, then puts another key '6' with value of 13
    Expected Results: lru.status() returns [['6',13]]
    """
    cache = LRUCache(1)
    cache.put('5',15)
    cache.put('6',13)
    assert cache.get('5') == -1
    assert cache.status() == [['6',13]]

def test_delete_key():
    """
    Test: Tests to verify that deletion of key deletes the key and its recency
    Procedure: create a LRUCache object with capacity of 1, puts the key '5' with value of 15, then deletes the key
    Expected Results: lru.status returns an empty array
    """
    cache = LRUCache(1)
    cache.put('5',15)
    cache.delete('5')
    assert cache.status() == []
     
def test_delete_nonexistent_key():
    """
    Test: Tests to verify that deletion of a nonexistent key does nothing
    Procedure: create a LRUCache object with capacity of 1, puts the key '5' with value of 15, then deletes the key '6'
    Expected Results: lru.status returns the ['5',15]
    """
    cache = LRUCache(1)
    cache.put('5',15)
    cache.delete('6')
    assert cache.status() == [['5',15]]   

def test_status_returns_left_to_right():
    """
    Test: Tests that status returns entries from least recently used to most recently used
    Procedure: create a LRUCache object with capacity of 3, puts the key '5' with value of 15, '6' with value of 16, '7' with value of 17
    Expected Results: lru.status returns the [['5',15],['6',16],['7',17]]
    """
    cache = LRUCache(3)
    cache.put('5',15)
    cache.put('6',16)
    cache.put('7',17)
    assert cache.status() == [['5',15],['6',16],['7',17]]       

def test_get_affects_eviction():
    """
    Test: get should make a key most recently used.

    Procedure:
        capacity = 2
        put 1
        put 2
        get 1
        put 3

    Expected:
        key 2 is evicted because key 1 was recently used.
    """
    cache = LRUCache(2)

    cache.put('1', 10)
    cache.put('2', 20)
    assert cache.get('1') == 10

    cache.put('3', 30)

    assert cache.get('2') == -1
    assert cache.status() == [['1', 10], ['3', 30]]

def test_init_with_zero_capacity_raises_value_error():
    """
    Test: LRUCache should reject zero capacity.

    Procedure:
        Create an LRUCache with capacity 0.

    Expected:
        ValueError is raised.
    """
    with pytest.raises(ValueError):
        LRUCache(0)

def test_init_with_negative_capacity_raises_value_error():
    """
    Test: LRUCache should reject negative capacity.

    Procedure:
        Create an LRUCache with negative capacity.

    Expected:
        ValueError is raised.
    """
    with pytest.raises(ValueError):
        LRUCache(-1)