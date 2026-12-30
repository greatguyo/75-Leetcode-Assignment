# 2352. Equal Row and Column Pairs

**Difficulty:** Medium  
**Pattern:** Hash Map (tuples as keys)  
**Language:** Python  
**Status:** Accepted

## Proof

![Accepted submission](images/equal-row-and-column-pairs.png)

## 1. Problem in My Own Words

In an n x n grid, count the pairs (row, column) where the row and the column contain the same elements in the same order.

## 2. Key Idea / Pattern

Turn every row into a tuple and count them in a Counter. Then turn each column into a tuple and add how many rows equal it.

## 3. Step-by-Step Approach

1. rows = Counter(tuple(r) for r in grid).
2. Use zip(*grid) to iterate over the columns.
3. For each column, add rows[tuple(col)].
4. Return the total.

## 4. Walkthrough on an Example

**Input:**

```text
grid = [[3,2,1],[1,7,6],[2,7,7]]
```

**Trace:**

```text
rows: (3,2,1) (1,7,6) (2,7,7)
columns: (3,1,2) (2,7,7) (1,6,7)
column (2,7,7) equals row 3 -> 1 pair
```

**Output:** `1`

## 5. Complexity

**Time Complexity: O(n^2)**

Every cell is turned into a tuple once.

**Space Complexity: O(n^2)**

All rows are stored in the counter.

## 6. Edge Cases

- 1 x 1 grid: always 1.
- Identical rows give multiple pairs.
- Only order matters; (1,2) is not the same as (2,1).
- No equal pairs: 0.

## 7. Attempts and Mistakes

_Write your own attempts here: wrong answers, errors, or ideas you tried first, and what you changed to get Accepted._

**Common pitfall to watch for:** Using lists as dictionary keys; lists are not hashable, tuples are.
