# 1207. Unique Number of Occurrences

**Difficulty:** Easy  
**Pattern:** Hash Map / Hash Set  
**Language:** Python  
**Status:** Accepted

## Proof

![Accepted submission](images/unique-number-of-occurrences.png)

## 1. Problem in My Own Words

Return true if every distinct value in the array has a different number of occurrences.

## 2. Key Idea / Pattern

Count each value with a Counter. The counts are all unique exactly when turning the counts into a set does not shrink it.

## 3. Step-by-Step Approach

1. counts = Counter(arr).
2. Compare len(set(counts.values())) with len(counts).
3. Return True if they are equal.

## 4. Walkthrough on an Example

**Input:**

```text
arr = [1, 2, 2, 1, 1, 3]
```

**Trace:**

```text
counts = {1: 3, 2: 2, 3: 1}
values = {3, 2, 1}  -> 3 values, 3 keys
```

**Output:** `true`

## 5. Complexity

**Time Complexity: O(n)**

Counting is one pass.

**Space Complexity: O(n)**

The counter and set.

## 6. Edge Cases

- All elements equal: one count, so true.
- All elements different: counts are all 1, so false when there is more than one.
- Single element: true.
- Negative values.

## 7. Attempts and Mistakes

_Write your own attempts here: wrong answers, errors, or ideas you tried first, and what you changed to get Accepted._

**Common pitfall to watch for:** Checking whether the values are unique instead of the counts.
