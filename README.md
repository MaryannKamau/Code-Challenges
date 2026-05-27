#  Linked List & Array Coding Challenges

This repository contains optimized solutions for two core computer science algorithm challenges focusing on array parsing and dynamic data structure pointer manipulation.

---

##  Files Included

1. `count_positives_sum_negatives.py` (Array Processing Warmup)
2. `merge_two_lists.py` (LeetCode: Merge Two Sorted Lists)

---

## Code Explanations

### 1. Count Positives / Sum Negatives
* **Approach:** Iterates through a primitive array using a single loop (`O(n)` time complexity). It initializes two counters, incrementing the count tracker for values greater than zero, and accumulating elements below zero. It includes explicit guards to catch empty or null arrays immediately.

### 2. Merge Two Sorted Lists (LeetCode #21)
* **Approach:** Uses a **Two-Pointer technique** coupled with a tracking `dummy` placeholder node. It compares the values at the head nodes of both lists, dynamically adjusting structural link pointers (`.next`) to sequence nodes from lowest to highest without allocating new node blocks in memory. Leftover sequences are attached cleanly in `O(1)` time once one list runs out of elements.
