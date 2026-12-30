from collections import Counter


class Solution:
    def equalPairs(self, grid: list[list[int]]) -> int:
        rows = Counter(tuple(row) for row in grid)
        return sum(rows[tuple(col)] for col in zip(*grid))
