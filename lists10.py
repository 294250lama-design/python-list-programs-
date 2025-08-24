"""
10. Rotate List
Rotate a list to the right by k positions.
Input: List: [1, 2, 3, 4, 5], k: 2
Output: [4, 5, 1, 2, 3]
"""

lists = [1, 2, 3, 4, 5]
rotate = 2
rotate = rotate % len(lists)
rotated = lists[-rotate:] + lists[:-rotate]
print(rotated)
