"""
6. Remove Duplicates
Remove all duplicates from a list while preserving order.
Input: [1, 2, 2, 3, 1, 4]
Output: [1, 2, 3, 4]
"""

list = [1, 2, 2, 3, 1, 4]
result = []
for item in list:
    if item not in result:
        result.append(item)
print(result)
