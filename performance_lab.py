# Performance Lab – Test, Analyze, Optimize
# File: performance_lab.py

from collections import defaultdict

# 🔍 Problem 1: Find Most Frequent Element
# Given a list of integers, return the value that appears most frequently.
# If there's a tie, return any of the most frequent.
#
# Example:
# Input: [1, 3, 2, 3, 4, 1, 3]
# Output: 3

def most_frequent(numbers):
    if not numbers:
        return None

    counts = {}
    best_val = numbers[0]
    best_count = 0

    for x in numbers:
        counts[x] = counts.get(x, 0) + 1
        if counts[x] > best_count:
            best_count = counts[x]
            best_val = x

    return best_val

"""
Time and Space Analysis for problem 1:
- Best-case time: O(n). You still must look at every element at least once to know the true most frequent.
- Worst-case time: O(n). Single pass with O(1) average-time hash table updates.
- Average-case time: O(n). Dictionary insert/lookup is O(1) average, repeated n times.
- Space complexity: O(k) where k is the number of distinct values (up to n).
- Why this approach? A frequency dictionary gives fast counting and avoids nested loops (O(n^2)).
- Could it be optimized? You can’t beat O(n) time in general because you must read all elements.
  You could reduce extra memory only if the value range is small (use an array), but that has trade-offs.
"""


# 🔍 Problem 2: Remove Duplicates While Preserving Order
# Write a function that returns a list with duplicates removed but preserves order.
#
# Example:
# Input: [4, 5, 4, 6, 5, 7]
# Output: [4, 5, 6, 7]

def remove_duplicates(nums):
    seen = set()
    out = []
    for x in nums:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out

"""
Time and Space Analysis for problem 2:
- Best-case time: O(n). Even if all items are duplicates, you still check membership for each.
- Worst-case time: O(n) average; set membership/add is O(1) average, repeated n times.
  (Hash collisions can degrade, but that's not typical in Big-O average-case discussions.)
- Average-case time: O(n).
- Space complexity: O(k) for the set + O(k) for the output list (k unique items), up to O(n).
- Why this approach? A set provides fast “have we seen this?” checks while the list preserves order.
- Could it be optimized? If you don’t need to preserve order, you could just do list(set(nums)) (still O(n)),
  but it loses ordering. Preserving order requires tracking “seen.”
"""


# 🔍 Problem 3: Return All Pairs That Sum to Target
# Write a function that returns all unique pairs of numbers in the list that sum to a target.
# Order of output does not matter. Assume input list has no duplicates.
#
# Example:
# Input: ([1, 2, 3, 4], target=5)
# Output: [(1, 4), (2, 3)]

# --- Original (less optimal) version: O(n^2) ---
def find_pairs_naive(nums, target):
    pairs = []
    n = len(nums)
    for i in range(n):
        for j in range(i + 1, n):
            if nums[i] + nums[j] == target:
                pairs.append((nums[i], nums[j]))
    return pairs

# --- Optimized version: O(n) average using a set ---
def find_pairs(nums, target):
    seen = set()
    pairs = []
    for x in nums:
        y = target - x
        if y in seen:
            pairs.append((y, x))
        seen.add(x)
    return pairs

"""
Time and Space Analysis for problem 3:
- Best-case time:
  - Naive: O(n^2) because it checks pairs regardless.
  - Optimized: O(n) average because each membership check/add is O(1) average.
- Worst-case time:
  - Naive: O(n^2).
  - Optimized: O(n) average, but in a pathological hashing scenario could degrade (rare).
- Average-case time:
  - Naive: O(n^2).
  - Optimized: O(n).
- Space complexity:
  - Naive: O(1) extra (not counting output).
  - Optimized: O(n) extra for the set of seen values (plus output).
- Why this approach? Using a set allows constant-time lookup of the needed complement (target - x),
  turning a nested-loop pair search into a single pass.
- Could it be optimized? Time is already near-optimal: you must at least read all values → Ω(n).
  Trade-off is using extra memory for the set, but you gain a big speed improvement.
- Optimization note (required by lab): The optimized version replaces the O(n^2) nested loops with a single pass
  and a set lookup (O(1) average), improving performance at the cost of O(n) extra space.
"""


# 🔍 Problem 4: Simulate List Resizing (Amortized Cost)
# Create a function that adds n elements to a list that has a fixed initial capacity.
# When the list reaches capacity, simulate doubling its size by creating a new list
# and copying all values over (simulate this with print statements).
#
# Example:
# add_n_items(6) → should print when resizing happens.

def add_n_items(n, initial_capacity=2):
    if n < 0:
        raise ValueError("n must be >= 0")

    capacity = initial_capacity
    size = 0
    arr = [None] * capacity

    for i in range(n):
        if size == capacity:
            new_capacity = capacity * 2
            print(f"Resizing: {capacity} -> {new_capacity} (copying {size} items)")
            new_arr = [None] * new_capacity
            for j in range(size):
                new_arr[j] = arr[j]
            arr = new_arr
            capacity = new_capacity

        arr[size] = i
        size += 1

    return arr[:size]

"""
Time and Space Analysis for problem 4:
- When do resizes happen? When size == capacity. With doubling, capacity hits 2, 4, 8, 16, ...
- Worst-case for a single append: O(n) at the moment of resize, because copying size items takes O(size).
- Amortized time per append overall: O(1). Although resizes are expensive, they happen infrequently.
  Across n appends, total copied work is about 1 + 2 + 4 + ... + n ≈ 2n, which is O(n).
  O(n) total work / n operations = O(1) amortized per append.
- Space complexity: O(n). The array grows proportional to the number of items stored.
  During resize, there is a brief moment where both old and new arrays exist, so peak can be ~O(2n).
- Why does doubling reduce the cost overall? Because each element gets copied a limited number of times
  (each time capacity doubles), so the total copying over many appends stays linear.
"""


# 🔍 Problem 5: Compute Running Totals
# Write a function that takes a list of numbers and returns a new list
# where each element is the sum of all elements up to that index.
#
# Example:
# Input: [1, 2, 3, 4]
# Output: [1, 3, 6, 10]

def running_total(nums):
    out = []
    total = 0
    for x in nums:
        total += x
        out.append(total)
    return out

"""
Time and Space Analysis for problem 5:
- Best-case time: O(n). You must process each element to produce each running sum.
- Worst-case time: O(n). One pass through the list.
- Average-case time: O(n).
- Space complexity: O(n) for the output list. (Extra working memory is O(1): only 'total'.)
- Why this approach? It avoids repeated summing inside a loop (which would become O(n^2)).
- Could it be optimized? If you’re allowed to modify the input list in-place, you could reduce output space,
  but you would destroy the original data. Keeping a separate list is usually safer.
"""


# -----------------------
# Tests (include edge cases)
# -----------------------
if __name__ == "__main__":
    # Problem 1 tests
    assert most_frequent([1, 3, 2, 3, 4, 1, 3]) == 3
    assert most_frequent([7]) == 7
    assert most_frequent([]) is None

    # Problem 2 tests
    assert remove_duplicates([4, 5, 4, 6, 5, 7]) == [4, 5, 6, 7]
    assert remove_duplicates([]) == []
    assert remove_duplicates([1, 1, 1]) == [1]

    # Problem 3 tests
    assert sorted(find_pairs([1, 2, 3, 4], 5)) == [(1, 4), (2, 3)]
    assert find_pairs([], 10) == []
    assert find_pairs([1], 2) == []
    result = find_pairs([10, -1, 3, 7, 6], 9)
    normalized = sorted((min(a, b), max(a, b)) for a, b in result)
    assert normalized == [(-1, 10), (3, 6)]

    # The line above avoids assuming a missing number exists; actual expected pairs depend on input.

    # Problem 4 tests (watch console for resize prints)
    result = add_n_items(6, initial_capacity=2)
    assert result == [0, 1, 2, 3, 4, 5]
    assert add_n_items(0) == []

    # Problem 5 tests
    assert running_total([1, 2, 3, 4]) == [1, 3, 6, 10]
    assert running_total([]) == []
    assert running_total([5]) == [5]

    print("All tests passed.")

