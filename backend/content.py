"""Seed content: topics, lessons, problems, MCQs for DSA + SDET prep."""

TOPICS = [
    # ---------------- BEGINNER ----------------
    {
        "slug": "arrays",
        "title": "Arrays",
        "level": "Beginner",
        "order": 1,
        "icon": "Boxes",
        "tagline": "Contiguous memory, indexed access — the foundation of everything.",
        "lessons": [
            {
                "title": "What is an Array?",
                "duration": "8 min",
                "content": (
                    "An **array** is a contiguous block of memory holding elements of the same type. "
                    "Each element is reachable in O(1) time using its index.\n\n"
                    "### Why arrays matter for SDETs\n"
                    "Most test data — user lists, API responses, CSV rows — arrives as arrays. "
                    "Knowing array operations cold makes you faster at writing assertions and data fixtures.\n\n"
                    "### Core operations & complexity\n"
                    "- Access by index: **O(1)**\n"
                    "- Search (unsorted): **O(n)**\n"
                    "- Insert/Delete at end: **O(1)** amortized\n"
                    "- Insert/Delete at middle: **O(n)** (shift required)\n\n"
                    "### Two-pointer pattern\n"
                    "Two indices walking the array — classic for sorted-array problems, palindromes, "
                    "and removing duplicates in place. It turns many O(n²) brute-force loops into O(n)."
                ),
                "code_example": (
                    "# Two-pointer: reverse an array in place\n"
                    "def reverse(arr):\n"
                    "    i, j = 0, len(arr) - 1\n"
                    "    while i < j:\n"
                    "        arr[i], arr[j] = arr[j], arr[i]\n"
                    "        i += 1\n"
                    "        j -= 1\n"
                    "    return arr\n\n"
                    "# Time: O(n)  Space: O(1)"
                ),
            }
        ],
        "problems": [
            {
                "title": "Two Sum",
                "difficulty": "Easy",
                "statement": (
                    "Given an array of integers `nums` and a target integer `target`, return the "
                    "indices of the two numbers such that they add up to `target`. You may assume "
                    "exactly one solution exists.\n\n"
                    "**Example**\n"
                    "Input:  nums = [2, 7, 11, 15], target = 9\n"
                    "Output: [0, 1]"
                ),
                "hint": "Use a hash map of value -> index. For each num, check if (target - num) exists.",
                "starter_code": (
                    "def two_sum(nums, target):\n"
                    "    # your code here\n"
                    "    pass\n"
                ),
                "solution": (
                    "def two_sum(nums, target):\n"
                    "    seen = {}\n"
                    "    for i, n in enumerate(nums):\n"
                    "        if target - n in seen:\n"
                    "            return [seen[target - n], i]\n"
                    "        seen[n] = i\n"
                    "# Time: O(n)  Space: O(n)"
                ),
            },
            {
                "title": "Maximum Subarray (Kadane)",
                "difficulty": "Medium",
                "statement": (
                    "Given an integer array, find the contiguous subarray (containing at least one "
                    "number) which has the largest sum, and return that sum.\n\n"
                    "**Example**\n"
                    "Input:  [-2,1,-3,4,-1,2,1,-5,4]\n"
                    "Output: 6  (subarray [4,-1,2,1])"
                ),
                "hint": "Track running sum; reset to current element when running sum drops below it.",
                "starter_code": "def max_subarray(nums):\n    pass\n",
                "solution": (
                    "def max_subarray(nums):\n"
                    "    best = cur = nums[0]\n"
                    "    for n in nums[1:]:\n"
                    "        cur = max(n, cur + n)\n"
                    "        best = max(best, cur)\n"
                    "    return best\n"
                    "# Time: O(n)  Space: O(1)"
                ),
            },
        ],
        "quiz": [
            {
                "question": "What is the time complexity to access an element by index in an array?",
                "options": ["O(1)", "O(log n)", "O(n)", "O(n log n)"],
                "answer": 0,
                "explanation": "Arrays use contiguous memory — the address is computed directly from the index.",
            },
            {
                "question": "Inserting an element at the beginning of an array of size n requires:",
                "options": ["O(1)", "O(log n)", "O(n)", "O(n²)"],
                "answer": 2,
                "explanation": "All existing elements must shift right by one position.",
            },
            {
                "question": "Which pattern is best to find a pair summing to a target in a SORTED array?",
                "options": ["Hash map", "Two pointers", "Stack", "Recursion"],
                "answer": 1,
                "explanation": "On a sorted array, two pointers from both ends gives O(n) time and O(1) space.",
            },
        ],
    },
    {
        "slug": "strings",
        "title": "Strings",
        "level": "Beginner",
        "order": 2,
        "icon": "Type",
        "tagline": "Immutable sequences of characters — the bread and butter of test assertions.",
        "lessons": [
            {
                "title": "String Fundamentals",
                "duration": "7 min",
                "content": (
                    "Strings are sequences of characters. In Python and Java they are **immutable**, "
                    "meaning every modification creates a new string.\n\n"
                    "### Patterns every SDET should know\n"
                    "1. **Sliding window** — find substrings matching a property\n"
                    "2. **Two pointer** — palindromes, reversing\n"
                    "3. **Hash counting** — anagrams, frequency checks\n\n"
                    "### Watch out for\n"
                    "Building strings with `s += c` in a loop is **O(n²)** in many languages because "
                    "each += creates a new string. Use a list buffer and `.join()` for O(n)."
                ),
                "code_example": (
                    "# Check if a string is a palindrome\n"
                    "def is_palindrome(s):\n"
                    "    s = ''.join(c.lower() for c in s if c.isalnum())\n"
                    "    return s == s[::-1]"
                ),
            }
        ],
        "problems": [
            {
                "title": "Valid Anagram",
                "difficulty": "Easy",
                "statement": (
                    "Given two strings `s` and `t`, return true if `t` is an anagram of `s`, "
                    "and false otherwise.\n\n"
                    "**Example**: s='listen', t='silent' → true"
                ),
                "hint": "Compare character frequency maps, or sort both strings.",
                "starter_code": "def is_anagram(s, t):\n    pass\n",
                "solution": (
                    "from collections import Counter\n"
                    "def is_anagram(s, t):\n"
                    "    return Counter(s) == Counter(t)\n"
                    "# Time: O(n)  Space: O(1) (26 letters)"
                ),
            },
            {
                "title": "Longest Substring Without Repeating Characters",
                "difficulty": "Medium",
                "statement": (
                    "Given a string, find the length of the longest substring without repeating characters.\n\n"
                    "**Example**: 'abcabcbb' → 3 ('abc')"
                ),
                "hint": "Sliding window with a set or last-seen-index map.",
                "starter_code": "def length_of_longest_substring(s):\n    pass\n",
                "solution": (
                    "def length_of_longest_substring(s):\n"
                    "    last = {}\n"
                    "    left = best = 0\n"
                    "    for right, c in enumerate(s):\n"
                    "        if c in last and last[c] >= left:\n"
                    "            left = last[c] + 1\n"
                    "        last[c] = right\n"
                    "        best = max(best, right - left + 1)\n"
                    "    return best"
                ),
            },
        ],
        "quiz": [
            {
                "question": "What's the cost of repeated `s += c` inside a loop in Python?",
                "options": ["O(n)", "O(n log n)", "O(n²)", "O(1)"],
                "answer": 2,
                "explanation": "Strings are immutable, so each concatenation copies the whole string.",
            },
            {
                "question": "Which technique is best for 'longest substring with K distinct chars'?",
                "options": ["Recursion", "Sliding window", "Backtracking", "DFS"],
                "answer": 1,
                "explanation": "Sliding window with a hash map of counts is the canonical pattern.",
            },
        ],
    },
    {
        "slug": "hash-tables",
        "title": "Hash Tables",
        "level": "Beginner",
        "order": 3,
        "icon": "Hash",
        "tagline": "Average O(1) lookup — the SDET's secret weapon for assertions.",
        "lessons": [
            {
                "title": "Hash Tables Demystified",
                "duration": "6 min",
                "content": (
                    "A hash table maps keys to values using a **hash function** that converts the key "
                    "into an array index.\n\n"
                    "### Average vs worst case\n"
                    "- Average insert/lookup/delete: **O(1)**\n"
                    "- Worst case (many collisions): **O(n)**\n\n"
                    "### SDET use cases\n"
                    "- De-duplicating test data\n"
                    "- Counting occurrences of API responses\n"
                    "- Fast set-membership for assertion helpers (`expected ⊆ actual`)\n\n"
                    "### Python tools\n"
                    "- `dict` — key → value\n"
                    "- `set` — unique keys\n"
                    "- `collections.Counter` — frequency tally\n"
                    "- `collections.defaultdict(list)` — group-by"
                ),
                "code_example": (
                    "from collections import Counter\n"
                    "responses = ['200', '200', '500', '404', '200']\n"
                    "Counter(responses)  # Counter({'200': 3, '500': 1, '404': 1})"
                ),
            }
        ],
        "problems": [
            {
                "title": "Group Anagrams",
                "difficulty": "Medium",
                "statement": (
                    "Group strings that are anagrams of one another.\n\n"
                    "Input:  ['eat','tea','tan','ate','nat','bat']\n"
                    "Output: [['eat','tea','ate'], ['tan','nat'], ['bat']]"
                ),
                "hint": "Use sorted string (or tuple of letter counts) as the dictionary key.",
                "starter_code": "def group_anagrams(strs):\n    pass\n",
                "solution": (
                    "from collections import defaultdict\n"
                    "def group_anagrams(strs):\n"
                    "    g = defaultdict(list)\n"
                    "    for s in strs:\n"
                    "        g[''.join(sorted(s))].append(s)\n"
                    "    return list(g.values())"
                ),
            }
        ],
        "quiz": [
            {
                "question": "Average time for hash table lookup is:",
                "options": ["O(1)", "O(log n)", "O(n)", "O(n log n)"],
                "answer": 0,
                "explanation": "Good hash functions give near constant time on average.",
            },
            {
                "question": "Worst-case behaviour of a hash table?",
                "options": ["O(1)", "O(log n)", "O(n)", "O(n²)"],
                "answer": 2,
                "explanation": "With pathological collisions, all keys land in one bucket.",
            },
        ],
    },
    {
        "slug": "stacks-queues",
        "title": "Stacks & Queues",
        "level": "Beginner",
        "order": 4,
        "icon": "Layers",
        "tagline": "LIFO and FIFO — the workhorses behind undo, BFS, and validation.",
        "lessons": [
            {
                "title": "Stacks (LIFO) & Queues (FIFO)",
                "duration": "7 min",
                "content": (
                    "**Stack** — Last In, First Out. Push & pop both at the top. Used for matching "
                    "brackets, undo functionality, and DFS.\n\n"
                    "**Queue** — First In, First Out. Push at tail, pop at head. Used for BFS, "
                    "task scheduling, and request buffers.\n\n"
                    "Both support push/pop in **O(1)**.\n\n"
                    "### Python\n"
                    "- Stack: built-in `list` with `.append()` / `.pop()`\n"
                    "- Queue: `collections.deque` with `.append()` / `.popleft()`"
                ),
                "code_example": (
                    "from collections import deque\n"
                    "q = deque()\n"
                    "q.append(1); q.append(2); q.append(3)\n"
                    "q.popleft()  # 1"
                ),
            }
        ],
        "problems": [
            {
                "title": "Valid Parentheses",
                "difficulty": "Easy",
                "statement": (
                    "Given a string containing `()[]{}`, determine if it is balanced.\n\n"
                    "**Example**: '({[]})' → true,  '([)]' → false"
                ),
                "hint": "Push opening brackets; on closing, check the top matches.",
                "starter_code": "def is_valid(s):\n    pass\n",
                "solution": (
                    "def is_valid(s):\n"
                    "    pairs = {')': '(', ']': '[', '}': '{'}\n"
                    "    stack = []\n"
                    "    for c in s:\n"
                    "        if c in pairs:\n"
                    "            if not stack or stack.pop() != pairs[c]:\n"
                    "                return False\n"
                    "        else:\n"
                    "            stack.append(c)\n"
                    "    return not stack"
                ),
            }
        ],
        "quiz": [
            {
                "question": "Which data structure underlies the standard BFS algorithm?",
                "options": ["Stack", "Queue", "Heap", "Hash table"],
                "answer": 1,
                "explanation": "BFS expands nodes level-by-level — that's a FIFO queue.",
            },
            {
                "question": "Validating balanced brackets is naturally solved with:",
                "options": ["Queue", "Stack", "Tree", "Set"],
                "answer": 1,
                "explanation": "The most-recent opener must match the next closer — pure LIFO.",
            },
        ],
    },
    # ---------------- INTERMEDIATE ----------------
    {
        "slug": "linked-lists",
        "title": "Linked Lists",
        "level": "Intermediate",
        "order": 5,
        "icon": "Link",
        "tagline": "Nodes joined by pointers — practice your pointer surgery.",
        "lessons": [
            {
                "title": "Singly Linked Lists",
                "duration": "8 min",
                "content": (
                    "A linked list is a chain of nodes. Each node holds a value and a pointer (`next`) "
                    "to the next node.\n\n"
                    "### Operations\n"
                    "- Access by index: **O(n)** (no random access)\n"
                    "- Insert/Delete at head: **O(1)**\n"
                    "- Insert/Delete at tail (with tail pointer): **O(1)**\n\n"
                    "### Famous patterns\n"
                    "- **Slow & fast pointer** — cycle detection (Floyd's), find middle\n"
                    "- **Dummy head** — eliminates edge cases when modifying head\n"
                    "- **Iterative reversal** — `prev, cur, next` triple-swap"
                ),
                "code_example": (
                    "class Node:\n"
                    "    def __init__(self, val, nxt=None):\n"
                    "        self.val = val\n"
                    "        self.next = nxt\n\n"
                    "def reverse(head):\n"
                    "    prev = None\n"
                    "    while head:\n"
                    "        head.next, prev, head = prev, head, head.next\n"
                    "    return prev"
                ),
            }
        ],
        "problems": [
            {
                "title": "Detect Cycle in Linked List",
                "difficulty": "Medium",
                "statement": "Given a linked list head, return True if it contains a cycle.",
                "hint": "Floyd's tortoise and hare — slow moves 1, fast moves 2. They meet if there's a cycle.",
                "starter_code": "def has_cycle(head):\n    pass\n",
                "solution": (
                    "def has_cycle(head):\n"
                    "    slow = fast = head\n"
                    "    while fast and fast.next:\n"
                    "        slow = slow.next\n"
                    "        fast = fast.next.next\n"
                    "        if slow is fast:\n"
                    "            return True\n"
                    "    return False"
                ),
            }
        ],
        "quiz": [
            {
                "question": "Cost of accessing the kth element in a singly linked list?",
                "options": ["O(1)", "O(log k)", "O(k)", "O(n²)"],
                "answer": 2,
                "explanation": "You must walk k pointers from the head.",
            },
            {
                "question": "Floyd's algorithm uses how many pointers?",
                "options": ["1", "2", "3", "n"],
                "answer": 1,
                "explanation": "Slow (1 step) and fast (2 steps) — that's it.",
            },
        ],
    },
    {
        "slug": "recursion",
        "title": "Recursion",
        "level": "Intermediate",
        "order": 6,
        "icon": "Repeat",
        "tagline": "A function calling itself — the soul of divide-and-conquer.",
        "lessons": [
            {
                "title": "Thinking Recursively",
                "duration": "9 min",
                "content": (
                    "A recursive function solves a problem by reducing it to smaller versions of itself.\n\n"
                    "### Every recursion needs two things\n"
                    "1. **Base case** — when to stop\n"
                    "2. **Recursive step** — how to shrink the input\n\n"
                    "### Watch your stack\n"
                    "Each call adds a frame to the call stack. Deep recursion (10⁴+ calls) can blow the "
                    "stack — convert to iteration or increase the limit when needed.\n\n"
                    "### Tail call vs head call\n"
                    "Python does NOT optimise tail calls — large recursive solutions may need conversion "
                    "to loops or explicit stacks."
                ),
                "code_example": (
                    "def factorial(n):\n"
                    "    if n <= 1:\n"
                    "        return 1\n"
                    "    return n * factorial(n - 1)\n\n"
                    "# Time: O(n)  Space: O(n) (call stack)"
                ),
            }
        ],
        "problems": [
            {
                "title": "Fibonacci with Memoization",
                "difficulty": "Easy",
                "statement": "Return the nth Fibonacci number efficiently.",
                "hint": "Naive recursion is O(2^n). Cache results with @lru_cache or a dict.",
                "starter_code": "def fib(n):\n    pass\n",
                "solution": (
                    "from functools import lru_cache\n"
                    "@lru_cache(maxsize=None)\n"
                    "def fib(n):\n"
                    "    if n < 2: return n\n"
                    "    return fib(n-1) + fib(n-2)\n"
                    "# Time: O(n)  Space: O(n)"
                ),
            }
        ],
        "quiz": [
            {
                "question": "What MUST every recursive function include?",
                "options": ["A loop", "A base case", "A return value", "A global"],
                "answer": 1,
                "explanation": "Without a base case the recursion never terminates.",
            }
        ],
    },
    {
        "slug": "trees",
        "title": "Trees & Binary Search Trees",
        "level": "Intermediate",
        "order": 7,
        "icon": "GitBranch",
        "tagline": "Hierarchical data — DOMs, file systems, decision trees.",
        "lessons": [
            {
                "title": "Binary Trees & Traversals",
                "duration": "10 min",
                "content": (
                    "A binary tree node has at most two children (left and right).\n\n"
                    "### Traversals (DFS)\n"
                    "- **Pre-order**: root → left → right\n"
                    "- **In-order**: left → root → right *(BST in-order = sorted)*\n"
                    "- **Post-order**: left → right → root\n\n"
                    "### Traversal (BFS)\n"
                    "- **Level-order** — use a queue\n\n"
                    "### Binary Search Tree property\n"
                    "For every node, all keys in the left subtree are smaller and all keys in the right "
                    "are larger. Search/insert/delete: **O(log n)** if balanced, **O(n)** worst case."
                ),
                "code_example": (
                    "def inorder(node, out):\n"
                    "    if not node: return\n"
                    "    inorder(node.left, out)\n"
                    "    out.append(node.val)\n"
                    "    inorder(node.right, out)"
                ),
            }
        ],
        "problems": [
            {
                "title": "Max Depth of Binary Tree",
                "difficulty": "Easy",
                "statement": "Return the maximum depth (number of nodes along the longest root-to-leaf path).",
                "hint": "1 + max(depth(left), depth(right)). Empty tree has depth 0.",
                "starter_code": "def max_depth(root):\n    pass\n",
                "solution": (
                    "def max_depth(root):\n"
                    "    if not root: return 0\n"
                    "    return 1 + max(max_depth(root.left), max_depth(root.right))"
                ),
            }
        ],
        "quiz": [
            {
                "question": "An in-order traversal of a BST yields keys in:",
                "options": ["Random order", "Reverse order", "Sorted order", "Level order"],
                "answer": 2,
                "explanation": "That's the defining property of BST in-order traversal.",
            }
        ],
    },
    {
        "slug": "sorting",
        "title": "Sorting Algorithms",
        "level": "Intermediate",
        "order": 8,
        "icon": "ArrowUpDown",
        "tagline": "From bubble to merge — pick the right tool for the dataset.",
        "lessons": [
            {
                "title": "Sorting Survey",
                "duration": "9 min",
                "content": (
                    "| Algorithm | Best | Average | Worst | Space | Stable |\n"
                    "|-----------|------|---------|-------|-------|--------|\n"
                    "| Bubble    | O(n) | O(n²)   | O(n²) | O(1)  | Yes |\n"
                    "| Insertion | O(n) | O(n²)   | O(n²) | O(1)  | Yes |\n"
                    "| Merge     | O(n log n) | O(n log n) | O(n log n) | O(n) | Yes |\n"
                    "| Quick     | O(n log n) | O(n log n) | O(n²) | O(log n) | No |\n"
                    "| Heap      | O(n log n) | O(n log n) | O(n log n) | O(1) | No |\n\n"
                    "### Which one do you actually use?\n"
                    "Python's `sorted()` and `list.sort()` use **Timsort** — a hybrid of merge and "
                    "insertion sort. It's **stable** and runs in O(n log n) worst case, O(n) on nearly-sorted data."
                ),
                "code_example": (
                    "# Quicksort (educational)\n"
                    "def quicksort(arr):\n"
                    "    if len(arr) <= 1: return arr\n"
                    "    pivot = arr[len(arr)//2]\n"
                    "    left  = [x for x in arr if x < pivot]\n"
                    "    mid   = [x for x in arr if x == pivot]\n"
                    "    right = [x for x in arr if x > pivot]\n"
                    "    return quicksort(left) + mid + quicksort(right)"
                ),
            }
        ],
        "problems": [
            {
                "title": "Merge Sorted Arrays",
                "difficulty": "Easy",
                "statement": "Given two sorted lists, merge them into one sorted list.",
                "hint": "Two pointers, append the smaller at each step.",
                "starter_code": "def merge(a, b):\n    pass\n",
                "solution": (
                    "def merge(a, b):\n"
                    "    i = j = 0\n"
                    "    out = []\n"
                    "    while i < len(a) and j < len(b):\n"
                    "        if a[i] <= b[j]:\n"
                    "            out.append(a[i]); i += 1\n"
                    "        else:\n"
                    "            out.append(b[j]); j += 1\n"
                    "    return out + a[i:] + b[j:]"
                ),
            }
        ],
        "quiz": [
            {
                "question": "Which sort has O(n²) worst case despite being commonly fast?",
                "options": ["Merge", "Quick", "Heap", "Tim"],
                "answer": 1,
                "explanation": "A bad pivot choice on already-sorted data degrades quicksort to O(n²).",
            }
        ],
    },
    {
        "slug": "searching",
        "title": "Searching",
        "level": "Intermediate",
        "order": 9,
        "icon": "Search",
        "tagline": "Linear and binary search — log-time lookups change everything.",
        "lessons": [
            {
                "title": "Binary Search Mastery",
                "duration": "8 min",
                "content": (
                    "Binary search works on a **sorted** sequence. Each iteration eliminates half the "
                    "remaining space, giving **O(log n)** time.\n\n"
                    "### The classic template\n"
                    "```\n"
                    "lo, hi = 0, n - 1\n"
                    "while lo <= hi:\n"
                    "    mid = (lo + hi) // 2\n"
                    "    if arr[mid] == target: return mid\n"
                    "    elif arr[mid] < target: lo = mid + 1\n"
                    "    else: hi = mid - 1\n"
                    "```\n\n"
                    "### Beyond exact match\n"
                    "Binary search the **answer space** of monotone problems — minimum capacity, "
                    "smallest k satisfying a predicate, etc. This pattern shows up everywhere in pro interviews."
                ),
                "code_example": (
                    "def bsearch(arr, target):\n"
                    "    lo, hi = 0, len(arr) - 1\n"
                    "    while lo <= hi:\n"
                    "        mid = (lo + hi) // 2\n"
                    "        if arr[mid] == target: return mid\n"
                    "        if arr[mid] < target: lo = mid + 1\n"
                    "        else: hi = mid - 1\n"
                    "    return -1"
                ),
            }
        ],
        "problems": [
            {
                "title": "Search Insert Position",
                "difficulty": "Easy",
                "statement": "Given a sorted array and a target, return the index where it is or would be inserted.",
                "hint": "Binary search; return `lo` at the end.",
                "starter_code": "def search_insert(arr, t):\n    pass\n",
                "solution": (
                    "def search_insert(arr, t):\n"
                    "    lo, hi = 0, len(arr)\n"
                    "    while lo < hi:\n"
                    "        mid = (lo + hi) // 2\n"
                    "        if arr[mid] < t: lo = mid + 1\n"
                    "        else: hi = mid\n"
                    "    return lo"
                ),
            }
        ],
        "quiz": [
            {
                "question": "Binary search REQUIRES the input to be:",
                "options": ["Unique", "Sorted", "All positive", "Of length 2^k"],
                "answer": 1,
                "explanation": "Halving works only if you can decide which half to discard.",
            }
        ],
    },
    # ---------------- PRO ----------------
    {
        "slug": "graphs",
        "title": "Graphs (BFS & DFS)",
        "level": "Pro",
        "order": 10,
        "icon": "Network",
        "tagline": "Nodes and edges — model anything from social networks to test dependencies.",
        "lessons": [
            {
                "title": "Graph Traversals",
                "duration": "11 min",
                "content": (
                    "A graph is a set of vertices (nodes) connected by edges. Common representations:\n\n"
                    "- **Adjacency list** — `dict[node] -> list[neighbour]`. Best for sparse graphs.\n"
                    "- **Adjacency matrix** — `n×n` boolean grid. Best for dense graphs.\n\n"
                    "### BFS\n"
                    "Uses a queue. Finds shortest path in **unweighted** graphs. Visits in waves.\n\n"
                    "### DFS\n"
                    "Uses recursion or a stack. Explores as deep as possible before backtracking. "
                    "Great for cycle detection, topological sort, connected components."
                ),
                "code_example": (
                    "from collections import deque\n"
                    "def bfs(graph, start):\n"
                    "    seen, q = {start}, deque([start])\n"
                    "    order = []\n"
                    "    while q:\n"
                    "        n = q.popleft()\n"
                    "        order.append(n)\n"
                    "        for nb in graph.get(n, []):\n"
                    "            if nb not in seen:\n"
                    "                seen.add(nb); q.append(nb)\n"
                    "    return order"
                ),
            }
        ],
        "problems": [
            {
                "title": "Number of Islands",
                "difficulty": "Medium",
                "statement": (
                    "Given a 2D grid of '1' (land) and '0' (water), count distinct islands "
                    "(connected vertically/horizontally)."
                ),
                "hint": "Iterate cells; on a land cell, DFS-flood to mark the whole island and count +1.",
                "starter_code": "def num_islands(grid):\n    pass\n",
                "solution": (
                    "def num_islands(grid):\n"
                    "    if not grid: return 0\n"
                    "    R, C = len(grid), len(grid[0])\n"
                    "    def dfs(r, c):\n"
                    "        if r<0 or c<0 or r>=R or c>=C or grid[r][c] != '1': return\n"
                    "        grid[r][c] = '0'\n"
                    "        dfs(r+1,c); dfs(r-1,c); dfs(r,c+1); dfs(r,c-1)\n"
                    "    count = 0\n"
                    "    for r in range(R):\n"
                    "        for c in range(C):\n"
                    "            if grid[r][c] == '1':\n"
                    "                count += 1; dfs(r, c)\n"
                    "    return count"
                ),
            }
        ],
        "quiz": [
            {
                "question": "Shortest path in an UNWEIGHTED graph is best found via:",
                "options": ["DFS", "BFS", "Dijkstra", "Bellman-Ford"],
                "answer": 1,
                "explanation": "BFS expands by levels — each level = one extra edge.",
            }
        ],
    },
    {
        "slug": "dynamic-programming",
        "title": "Dynamic Programming",
        "level": "Pro",
        "order": 11,
        "icon": "Layers3",
        "tagline": "Overlapping subproblems + optimal substructure = polynomial magic.",
        "lessons": [
            {
                "title": "DP: From Recursion to Tabulation",
                "duration": "12 min",
                "content": (
                    "DP solves problems by combining solutions to overlapping subproblems.\n\n"
                    "### Two flavours\n"
                    "- **Top-down (memoization)** — recursion + cache\n"
                    "- **Bottom-up (tabulation)** — build a table from the smallest case up\n\n"
                    "### Steps to derive a DP\n"
                    "1. Define `dp[i]` (or `dp[i][j]`) precisely — what does it mean?\n"
                    "2. Write the recurrence in terms of smaller indices\n"
                    "3. Identify base cases\n"
                    "4. Choose iteration order so dependencies are ready\n\n"
                    "### Classic examples\n"
                    "Fibonacci, climbing stairs, coin change, longest common subsequence, knapsack, edit distance."
                ),
                "code_example": (
                    "# Climbing Stairs: how many ways to climb n steps taking 1 or 2 at a time?\n"
                    "def climb(n):\n"
                    "    a, b = 1, 1\n"
                    "    for _ in range(n):\n"
                    "        a, b = b, a + b\n"
                    "    return a"
                ),
            }
        ],
        "problems": [
            {
                "title": "Coin Change",
                "difficulty": "Medium",
                "statement": (
                    "Given coins of distinct denominations and a total amount, return the fewest "
                    "coins needed to make that amount. Return -1 if impossible."
                ),
                "hint": "dp[a] = 1 + min(dp[a - c]) over all coins c ≤ a.",
                "starter_code": "def coin_change(coins, amount):\n    pass\n",
                "solution": (
                    "def coin_change(coins, amount):\n"
                    "    INF = float('inf')\n"
                    "    dp = [0] + [INF] * amount\n"
                    "    for a in range(1, amount + 1):\n"
                    "        for c in coins:\n"
                    "            if c <= a:\n"
                    "                dp[a] = min(dp[a], dp[a-c] + 1)\n"
                    "    return dp[amount] if dp[amount] != INF else -1"
                ),
            }
        ],
        "quiz": [
            {
                "question": "Two requirements for a DP solution to apply:",
                "options": [
                    "Sorted input + recursion",
                    "Overlapping subproblems + optimal substructure",
                    "Hash map + binary search",
                    "Stack + queue",
                ],
                "answer": 1,
                "explanation": "Those are the two textbook conditions for DP applicability.",
            }
        ],
    },
    {
        "slug": "greedy",
        "title": "Greedy Algorithms",
        "level": "Pro",
        "order": 12,
        "icon": "Zap",
        "tagline": "Locally optimal choices, globally good results — when they apply.",
        "lessons": [
            {
                "title": "Greedy Strategy",
                "duration": "8 min",
                "content": (
                    "A greedy algorithm makes the locally best choice at each step, hoping it leads to "
                    "a global optimum.\n\n"
                    "### When does greedy work?\n"
                    "When the problem has the **greedy-choice property** AND **optimal substructure**.\n"
                    "Proving greedy is correct usually requires an exchange argument.\n\n"
                    "### Classic problems\n"
                    "- Activity selection / interval scheduling\n"
                    "- Huffman coding\n"
                    "- Minimum spanning tree (Kruskal, Prim)\n"
                    "- Coin change with canonical coin systems (e.g., US)"
                ),
                "code_example": (
                    "# Maximum non-overlapping intervals\n"
                    "def max_intervals(intervals):\n"
                    "    intervals.sort(key=lambda x: x[1])  # by end time\n"
                    "    last_end = -float('inf')\n"
                    "    count = 0\n"
                    "    for s, e in intervals:\n"
                    "        if s >= last_end:\n"
                    "            count += 1; last_end = e\n"
                    "    return count"
                ),
            }
        ],
        "problems": [
            {
                "title": "Jump Game",
                "difficulty": "Medium",
                "statement": (
                    "Given an array where each element is your max jump from that position, "
                    "determine if you can reach the last index."
                ),
                "hint": "Track the furthest reachable index as you sweep left to right.",
                "starter_code": "def can_jump(nums):\n    pass\n",
                "solution": (
                    "def can_jump(nums):\n"
                    "    reach = 0\n"
                    "    for i, n in enumerate(nums):\n"
                    "        if i > reach: return False\n"
                    "        reach = max(reach, i + n)\n"
                    "    return True"
                ),
            }
        ],
        "quiz": [
            {
                "question": "Greedy works ONLY when the problem has:",
                "options": [
                    "Hash structure",
                    "Greedy choice property + optimal substructure",
                    "Sorted input",
                    "DP recurrence",
                ],
                "answer": 1,
                "explanation": "Both properties are required for greedy to be provably correct.",
            }
        ],
    },
    # ---------------- SDET specific ----------------
    {
        "slug": "sdet-complexity",
        "title": "SDET: Complexity for Tests",
        "level": "Pro",
        "order": 13,
        "icon": "Gauge",
        "tagline": "Test suites have Big-O too — keep your CI under 10 minutes.",
        "lessons": [
            {
                "title": "Big-O for Test Engineers",
                "duration": "9 min",
                "content": (
                    "Tests have time complexity just like production code — and slow suites compound.\n\n"
                    "### Common SDET anti-patterns\n"
                    "- **O(n²) cleanup**: deleting test data one-by-one inside a loop that itself iterates per test → quadratic.\n"
                    "- **Nested `sleep()`**: explicit waits multiply across pages.\n"
                    "- **Per-test login**: full UI auth in every test instead of a token fixture.\n\n"
                    "### Faster patterns\n"
                    "- Set up state via API, not UI\n"
                    "- Parallelise tests across workers (pytest-xdist)\n"
                    "- Reuse fixtures with appropriate scope (session/module)\n\n"
                    "### Assertion complexity\n"
                    "When asserting that a returned list equals an expected list:\n"
                    "- `actual == expected` — order-sensitive, O(n)\n"
                    "- `sorted(actual) == sorted(expected)` — O(n log n)\n"
                    "- `set(actual) == set(expected)` — order-free, drops duplicates, O(n)"
                ),
                "code_example": (
                    "# Slow: O(n) per test setup via UI\n"
                    "def test_user_flow_slow(driver):\n"
                    "    driver.get('/login'); driver.find_element(...).send_keys('user')\n"
                    "    # ... 4 more steps\n\n"
                    "# Fast: get a token once, reuse for all tests\n"
                    "@pytest.fixture(scope='session')\n"
                    "def auth_token(api):\n"
                    "    return api.post('/auth/login', json=creds).json()['token']"
                ),
            }
        ],
        "problems": [
            {
                "title": "Detect Duplicate API Responses",
                "difficulty": "Easy",
                "statement": (
                    "You receive a list of API response IDs from a stress test. Return True if any "
                    "ID is duplicated, in O(n) time."
                ),
                "hint": "Walk once with a set.",
                "starter_code": "def has_duplicate(ids):\n    pass\n",
                "solution": (
                    "def has_duplicate(ids):\n"
                    "    seen = set()\n"
                    "    for x in ids:\n"
                    "        if x in seen: return True\n"
                    "        seen.add(x)\n"
                    "    return False"
                ),
            }
        ],
        "quiz": [
            {
                "question": "Order-INDEPENDENT equality of two lists is best done with:",
                "options": ["a == b", "sorted(a) == sorted(b)", "Counter(a) == Counter(b)", "Both B and C"],
                "answer": 3,
                "explanation": "Counter handles duplicates correctly. Plain sorted also works if you don't care about microseconds.",
            },
            {
                "question": "What is the time complexity of UI login repeated inside every test?",
                "options": ["O(1) per suite", "O(n) per suite", "O(n²) per suite", "Independent of n"],
                "answer": 1,
                "explanation": "Linear in number of tests. API-token fixture flattens this to O(1) per suite.",
            },
        ],
    },
    {
        "slug": "sdet-patterns",
        "title": "SDET: Test Design Patterns",
        "level": "Pro",
        "order": 14,
        "icon": "TestTube2",
        "tagline": "Page Object, AAA, BDD — design tests like a senior would.",
        "lessons": [
            {
                "title": "Patterns That Win Interviews",
                "duration": "10 min",
                "content": (
                    "Interviewers will probe your familiarity with these patterns. Know them by name AND by code shape.\n\n"
                    "### 1. AAA — Arrange / Act / Assert\n"
                    "Three sections per test. Keeps each test obvious and isolated.\n\n"
                    "### 2. Page Object Model (POM)\n"
                    "Each page = a class that exposes high-level actions. Tests speak business language; "
                    "selectors live in one place — refactor-friendly.\n\n"
                    "### 3. BDD — Given / When / Then\n"
                    "Same idea as AAA but optimised for stakeholder readability (Gherkin, Cucumber).\n\n"
                    "### 4. Data-driven testing\n"
                    "One test body, many input/expected pairs (`@pytest.mark.parametrize`).\n\n"
                    "### 5. Test pyramid\n"
                    "Many unit tests → fewer integration → very few E2E. Inverted pyramid (mostly E2E) "
                    "is the #1 reason CI is slow."
                ),
                "code_example": (
                    "# AAA + parametrize\n"
                    "import pytest\n"
                    "@pytest.mark.parametrize('a,b,expected', [(1,2,3), (0,0,0), (-1,1,0)])\n"
                    "def test_add(a, b, expected):\n"
                    "    # Arrange\n"
                    "    calc = Calculator()\n"
                    "    # Act\n"
                    "    result = calc.add(a, b)\n"
                    "    # Assert\n"
                    "    assert result == expected"
                ),
            }
        ],
        "problems": [
            {
                "title": "Refactor to Page Object",
                "difficulty": "Medium",
                "statement": (
                    "Given a 50-line Selenium test full of `driver.find_element(By.ID, ...)` calls, "
                    "outline a Page Object refactor. (Conceptual — write a LoginPage skeleton.)"
                ),
                "hint": "Class per page, methods for user actions, locators as class constants.",
                "starter_code": "class LoginPage:\n    # locators and actions here\n    pass\n",
                "solution": (
                    "from selenium.webdriver.common.by import By\n\n"
                    "class LoginPage:\n"
                    "    URL = '/login'\n"
                    "    EMAIL = (By.ID, 'email')\n"
                    "    PASSWORD = (By.ID, 'password')\n"
                    "    SUBMIT = (By.CSS_SELECTOR, 'button[type=submit]')\n\n"
                    "    def __init__(self, driver):\n"
                    "        self.driver = driver\n\n"
                    "    def open(self):\n"
                    "        self.driver.get(self.URL); return self\n\n"
                    "    def login(self, email, password):\n"
                    "        self.driver.find_element(*self.EMAIL).send_keys(email)\n"
                    "        self.driver.find_element(*self.PASSWORD).send_keys(password)\n"
                    "        self.driver.find_element(*self.SUBMIT).click()\n"
                    "        return DashboardPage(self.driver)"
                ),
            }
        ],
        "quiz": [
            {
                "question": "The 'AAA' in unit testing stands for:",
                "options": [
                    "Always-Assert-Assert",
                    "Arrange-Act-Assert",
                    "Authenticate-Act-Authorize",
                    "Assemble-Assess-Approve",
                ],
                "answer": 1,
                "explanation": "Arrange your fixtures, Act on the code under test, Assert the outcome.",
            },
            {
                "question": "What pattern centralises CSS/XPath selectors per page?",
                "options": ["Singleton", "Factory", "Page Object Model", "Observer"],
                "answer": 2,
                "explanation": "POM keeps selectors in one class per page so UI changes touch one file.",
            },
            {
                "question": "A healthy test pyramid has the MOST tests at which layer?",
                "options": ["End-to-end UI", "Integration", "Unit", "Manual"],
                "answer": 2,
                "explanation": "Unit tests are fast and cheap — they should dominate.",
            },
        ],
    },
]
