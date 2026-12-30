# 1657. Determine if Two Strings Are Close

**Difficulty:** Medium  
**Pattern:** Hash Map / Counting  
**Language:** Python  
**Status:** Accepted

## Proof

![Accepted submission](images/determine-if-two-strings-are-close.png)

## 1. Problem in My Own Words

Two strings are close if you can turn one into the other by swapping any two characters, or by swapping all occurrences of two existing characters. Return true if word1 and word2 are close.

## 2. Key Idea / Pattern

Swapping positions means order does not matter, and swapping letters means their frequencies can be shuffled between letters. So two strings are close when they use the same set of letters and their sorted frequency lists are equal.

## 3. Step-by-Step Approach

1. If the lengths differ return False.
2. Count both strings with Counter.
3. Compare the sets of letters.
4. Compare the sorted lists of counts.
5. Return True only if both match.

## 4. Walkthrough on an Example

**Input:**

```text
word1 = "cabbba"
word2 = "abbccc"
```

**Trace:**

```text
counts1 = {c:1, a:2, b:3}  letters {a,b,c}  sorted counts [1,2,3]
counts2 = {a:1, b:2, c:3}  letters {a,b,c}  sorted counts [1,2,3]
```

**Output:** `true`

## 5. Complexity

**Time Complexity: O(n + m)**

Counting; sorting at most 26 counts is constant.

**Space Complexity: O(1)**

At most 26 letters stored.

## 6. Edge Cases

- Different lengths: false.
- Same letters but different frequencies: false.
- Same frequencies but different letters: false.
- Identical strings: true.

## 7. Attempts and Mistakes

_Write your own attempts here: wrong answers, errors, or ideas you tried first, and what you changed to get Accepted._

**Common pitfall to watch for:** Comparing only the sorted frequencies and forgetting to compare the letter sets.
