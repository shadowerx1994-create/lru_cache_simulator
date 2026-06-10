from src.cache_simulator import cache_simulator

def test_cache_simulator():
    """
    Test: Tests cache_simulator function
    Procedure: create a list of operations and call cache_simulator with capacity of 2 and the list of operations
    Expected Results: cache_simulator returns the expected results from the 'get' and 'status' operations in the order they were executed
    """
    operations = [
        ['put', '5', 15],
        ['put', '6', 13],
        ['get', '5'],
        ['put', '7', 17],
        ['get', '6'],
        ['status']
    ]
    expected_results = [15, -1, [['5', 15], ['7', 17]]]
    results = cache_simulator(2, operations)
    assert results == expected_results

def test_cache_simulator_delete():
    """
    Test: Tests cache_simulator function with delete operation
    Procedure: create a list of operations that includes a delete operation and call cache_simulator with capacity of 2 and the list of operations
    Expected Results: cache_simulator returns the expected results from the 'get' and 'status' operations in the order they were executed, and the delete operation successfully deletes the key
    """
    operations = [
        ['put', '5', 15],
        ['put', '6', 13],
        ['delete', '5'],
        ['get', '5'],
        ['status']
    ]
    expected_results = [-1, [['6', 13]]]
    results = cache_simulator(2, operations)
    assert results == expected_results

def test_cache_simulator_status_order_after_get():
    operations = [
        ['put', 'A', 10],
        ['put', 'B', 20],
        ['status'],
        ['get', 'A'],
        ['status'],
    ]

    expected_results = [
        [['A', 10], ['B', 20]],
        10,
        [['B', 20], ['A', 10]],
    ]

    assert cache_simulator(2, operations) == expected_results

def test_cache_simulator_delete_missing_key_does_nothing():
    operations = [
        ['put', 'A', 10],
        ['delete', 'B'],
        ['status'],
    ]

    expected_results = [
        [['A', 10]]
    ]

    assert cache_simulator(2, operations) == expected_results