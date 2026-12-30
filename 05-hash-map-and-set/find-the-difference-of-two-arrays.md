# 2215. Find the Difference of Two Arrays

**Difficulty:** Easy  
**Pattern:** Hash Set  
**Language:** Python  
**Status:** Accepted

## Proof

![Accepted submission](images/find-the-difference-of-two-arrays.png)

## 1. Problem in My Own Words

Return two lists: the distinct numbers in nums1 that are not in nums2, and the distinct numbers in nums2 that are not in nums1.

## 2. Key Idea / Pattern

Convert both arrays to sets (removes duplicates, O(1) lookups) and use set subtraction.

## 3. Step-by-Step Approach

1. a = set(nums1), b = set(nums2).
2. First answer is list(a - b).
3. Second answer is list(b - a).
4. Return both lists inside one list.

## 4. Walkthrough on an Example

**Input:**

```text
nums1 = [1, 2, 3]
nums2 = [2, 4, 6]
```

**Trace:**

```text
a = {1,2,3}, b = {2,4,6}
a - b = {1,3}
b - a = {4,6}
```

**Output:** `[[1, 3], [4, 6]]`

## 5. Complexity

**Time Complexity: O(n + m)**

Building sets and subtracting them is linear.

**Space Complexity: O(n + m)**

Two sets and the output lists.

## 6. Edge Cases

- Identical arrays: both lists empty.
- Duplicates: removed by the sets.
- No overlap: each list is the whole distinct set.
- Negative numbers.

## 7. Attempts and Mistakes

_Write your own attempts here: wrong answers, errors, or ideas you tried first, and what you changed to get Accepted._

**Common pitfall to watch for:** Returning duplicates by using lists instead of sets.
