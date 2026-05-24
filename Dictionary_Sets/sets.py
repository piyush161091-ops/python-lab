s = set()
print(type(s))  # <class 'set'>
s={}
print(type(s))  # <class 'dict'>
s = set([1, 2, 3])
print(type(s))  # <class 'set'>
print(s)  # Output: {1, 2, 3}
s.add(4)
print(s)  # Output: {1, 2, 3, 4}
s.add(2)
print(s)  # Output: {1, 2, 3, 4} (no duplicates)
s.remove(3)
print(s)  # Output: {1, 2, 4}
s.discard(5)  # No error if element not found
print(s)  # Output: {1, 2, 4}
s.pop()  # Removes and returns an arbitrary element
print(s)  # Output: Remaining elements
s.clear()
print(s)  # Output: set()
s1 = set([1, 2, 3])
s2 = set([3, 4, 5])
print(s1.union(s2))  # Output: {1, 2, 3, 4, 5}
print(s1.intersection(s2))  # Output: {3}
print(s1.difference(s2))  # Output: {1, 2}
print(s1.symmetric_difference(s2))  # Output: {1, 2, 4, 5}
print((s1).issubset(s2))  # Output: False
print(s1.issuperset(s2))  # Output: False
print(s1.isdisjoint(s2))  # Output: False
s1.update([4, 5])
print(s1)  # Output: {1, 2, 3, 4, 5}
s1.intersection_update([2, 3, 6])
print(s1)  # Output: {2, 3}
s1.difference_update([3])
print(s1)  # Output: {2}
s1.symmetric_difference_update([2, 4])
print(s1)  # Output: {4}
s1 = set([1, 2, 3])
s2 = set([3, 4, 5])
print(s1 <= s2)  # Output: False (subset)
print(s1 >= s2)  # Output: False (superset)
print(s1 < s2)   # Output: False (proper subset)
print(s1 > s2)   # Output: False (proper superset)
print(s1.isdisjoint(s2))  # Output: False
s3 = set([6, 7])
print(s1.isdisjoint(s3))  # Output: True
s = frozenset([1, 2, 3])
print(type(s))  # <class 'frozenset'>
print(s)  # Output: frozenset({1, 2, 3})
# Demonstrating various set methods in Python
s.add(4)  # Raises AttributeError: 'frozenset' object has no attribute 'add'
print(s)  # Output: frozenset({1, 2, 3})
s.remove(2)  # Raises AttributeError: 'frozenset' object has no attribute 'remove'
print(s)  # Output: frozenset({1, 2, 3})
s = frozenset([1, 2, 3])
s2 = frozenset([3, 4, 5])
print(s.union(s2))  # Output: frozenset({1, 2, 3, 4, 5})
print(s.intersection(s2))  # Output: frozenset({3})
print(s.difference(s2))  # Output: frozenset({1, 2})
print(s.symmetric_difference(s2))  # Output: frozenset({1, 2, 4, 5})
print(s <= s2)  # Output: False (subset)
print(s >= s2)  # Output: False (superset)
print(s.isdisjoint(s2))  # Output: False
print(s.isdisjoint(frozenset([6, 7])))  # Output: True
# Note: Methods that modify the set (like add, remove, update) are not available for frozenset
s1 = {1,2,[3,4],(5,6)}  # Raises TypeError: unhashable type: 'list'
print(s1)  # Output: {1, 2, (5, 6)}