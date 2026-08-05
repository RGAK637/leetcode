
# Two Sum — Notes

## Problem
Given an array of integers `nums` and an integer `target`, return indices of the two numbers such that they add up to `target`.

You may assume that each input would have exactly one solution, and you may not use the same element twice.

Example: `nums = [2,7,11,15], target = 9` → return indices `[0,1]` because `2 + 7 = 9`.

---

## Key Concepts Used

- Dictionary / hash map for O(1) average lookups.
- Iteration with index using `enumerate()` in Python to get both index and value.

## Python dictionary (quick reference)

- Create an empty dictionary: `prevMap = {}` or `prevMap = dict()`
- Common equivalents in other languages:
  - Java: `HashMap`
  - C++: `unordered_map`
  - JavaScript: `Map` or plain `Object`

Dictionary stores key : value pairs. Example:

```py
student = {
    "name": "John",
    "age": 20
}
```

Insert / assign:

```py
marks = {}
marks["Math"] = 95
marks["Science"] = 90
```

Access by key:

```py
print(marks["Math"])  # output: 95
```

---

## `enumerate()` (quick reference)

`enumerate()` yields pairs of `(index, value)` when iterating a sequence:

```py
nums = [2, 7, 11]
for i, n in enumerate(nums):
    print(i, n)

# output:
# 0 2
# 1 7
# 2 11
```

Use `enumerate()` when you need both the element and its index (useful for returning indices in Two Sum).

---

## Approach (Two Sum — common solution)

1. Initialize an empty dictionary `prevMap = {}` to store number -> index mappings.
2. Iterate through the list with index and value (using `enumerate(nums)`).
3. For each number `n`, compute `complement = target - n`.
4. If `complement` exists in `prevMap`, return `[prevMap[complement], current_index]`.
5. Otherwise add the current number and its index to `prevMap`.

This gives O(n) time and O(n) extra space.

### Python implementation

```py
def two_sum(nums, target):
    prevMap = {}  # value -> index
    for i, n in enumerate(nums):
        complement = target - n
        if complement in prevMap:
            return [prevMap[complement], i]
        prevMap[n] = i
    return None
```

### Complexity

- Time: O(n)
- Space: O(n)

---

## Edge cases / Notes

- If the problem allows multiple answers, this returns the first found pair.
- If no solution exists, function returns `None` (adjust as needed for the problem constraints).
- Be careful with duplicate numbers; storing the index in the map ensures correct indices are returned.

---

## Quick tips

- Always include a few test cases (small, with duplicates, negative numbers).
- Add short comments in your solution explaining the idea (hash map for complements).

---

## References / Further reading

- LeetCode Two Sum problem discussion and official solutions.


