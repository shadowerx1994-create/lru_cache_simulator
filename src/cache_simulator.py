from src.lru_cache import LRUCache

def cache_simulator(capacity: int, operations: list):
    """
    Simulates a cache with the given capacity and operations.

    Args:
        capacity: The maximum number of key-value pairs the cache can hold.
        operations: A list of operations to perform on the cache. Each operation is a list where the first element is the operation type ('put', 'get', 'delete', 'status') and the subsequent elements are the arguments for that operation.   
        
        
    Returns:
        A list of results from 'get' and 'status' operations in the order they were executed.
    """
    cache = LRUCache(capacity)
    results = []

    for operation in operations:
        op_type = operation[0]

        if op_type == 'put':
            _, key, value = operation
            cache.put(key, value)
        elif op_type == 'get':
            _, key = operation
            result = cache.get(key)
            results.append(result)
        elif op_type == 'delete':
            _, key = operation
            cache.delete(key)
        elif op_type == 'status':
            result = cache.status()
            results.append(result)

    return results

