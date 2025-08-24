"""
9. Find Second Largest
Find the second largest element in a list.
Input: [10, 5, 8, 12, 3]
Output: 10
"""

lists = [10, 5, 8, 12, 3]
unique = list(set(lists))
unique.sort()
second_largest = unique[-2]
print(second_largest)
