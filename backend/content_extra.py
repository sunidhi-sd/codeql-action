"""Additional problems frequently asked at product-based companies.

Each entry includes a `companies` list. New problems are MERGED into the existing
TOPICS structure at import time, and we also tag a curated subset of original
problems with companies they're known to be asked at.
"""

# ---------------------------------------------------------------------------
# Existing-problem company tags (by topic slug + problem title)
# ---------------------------------------------------------------------------
EXISTING_PROBLEM_COMPANIES = {
    ("arrays", "Two Sum"): ["Amazon", "Google", "Apple", "Microsoft", "Adobe"],
    ("arrays", "Maximum Subarray (Kadane)"): ["Amazon", "Microsoft", "LinkedIn", "Bloomberg"],
    ("strings", "Valid Anagram"): ["Amazon", "Bloomberg", "Uber"],
    ("strings", "Longest Substring Without Repeating Characters"): ["Amazon", "Google", "Facebook", "Adobe"],
    ("hash-tables", "Group Anagrams"): ["Amazon", "Facebook", "Uber"],
    ("stacks-queues", "Valid Parentheses"): ["Amazon", "Google", "Microsoft", "Bloomberg"],
    ("linked-lists", "Detect Cycle in Linked List"): ["Amazon", "Microsoft", "Bloomberg"],
    ("recursion", "Fibonacci with Memoization"): ["Amazon", "Adobe", "Apple"],
    ("trees", "Max Depth of Binary Tree"): ["LinkedIn", "Amazon", "Apple"],
    ("sorting", "Merge Sorted Arrays"): ["Amazon", "Microsoft", "Apple"],
    ("searching", "Search Insert Position"): ["Amazon", "Bloomberg"],
    ("graphs", "Number of Islands"): ["Amazon", "Google", "Facebook", "Microsoft"],
    ("dynamic-programming", "Coin Change"): ["Amazon", "Google", "Goldman Sachs"],
    ("greedy", "Jump Game"): ["Amazon", "Facebook", "Microsoft"],
    ("sdet-complexity", "Detect Duplicate API Responses"): ["Amazon", "Atlassian"],
    ("sdet-patterns", "Refactor to Page Object"): ["Microsoft", "Atlassian", "ThoughtWorks"],
}


# ---------------------------------------------------------------------------
# New problems — frequently asked at FAANG / product-based companies
# ---------------------------------------------------------------------------
EXTRA_PROBLEMS = {
    "arrays": [
        {
            "title": "Best Time to Buy and Sell Stock",
            "difficulty": "Easy",
            "companies": ["Amazon", "Facebook", "Google", "Bloomberg", "Apple"],
            "statement": (
                "You are given an array `prices` where `prices[i]` is the stock price on day `i`. "
                "Return the **maximum profit** you can achieve from one buy and one sell. Return 0 if no profit.\n\n"
                "**Example**\n"
                "Input:  [7,1,5,3,6,4]\n"
                "Output: 5  (buy on day 2 at 1, sell on day 5 at 6)"
            ),
            "hint": "Track the minimum price seen so far; at each day compute price - minSoFar.",
            "starter_code": "def max_profit(prices):\n    pass\n",
            "solution": (
                "def max_profit(prices):\n"
                "    best = 0\n"
                "    low = float('inf')\n"
                "    for p in prices:\n"
                "        low = min(low, p)\n"
                "        best = max(best, p - low)\n"
                "    return best\n"
                "# Time: O(n)  Space: O(1)"
            ),
        },
        {
            "title": "Container With Most Water",
            "difficulty": "Medium",
            "companies": ["Amazon", "Google", "Facebook", "Adobe"],
            "statement": (
                "Given an integer array `height`, find two lines that together with the x-axis form a "
                "container holding the most water. Return the maximum area.\n\n"
                "**Example**: [1,8,6,2,5,4,8,3,7] → 49"
            ),
            "hint": "Two pointers at both ends. Move the shorter wall inward each step.",
            "starter_code": "def max_area(height):\n    pass\n",
            "solution": (
                "def max_area(height):\n"
                "    i, j = 0, len(height) - 1\n"
                "    best = 0\n"
                "    while i < j:\n"
                "        h = min(height[i], height[j])\n"
                "        best = max(best, h * (j - i))\n"
                "        if height[i] < height[j]:\n"
                "            i += 1\n"
                "        else:\n"
                "            j -= 1\n"
                "    return best"
            ),
        },
        {
            "title": "Product of Array Except Self",
            "difficulty": "Medium",
            "companies": ["Amazon", "Facebook", "Apple", "LinkedIn"],
            "statement": (
                "Return an array `answer` such that `answer[i]` is the product of all elements of "
                "`nums` except `nums[i]`. Solve in O(n) without using division.\n\n"
                "**Example**: [1,2,3,4] → [24,12,8,6]"
            ),
            "hint": "Two passes: prefix product going right, then suffix product going left.",
            "starter_code": "def product_except_self(nums):\n    pass\n",
            "solution": (
                "def product_except_self(nums):\n"
                "    n = len(nums)\n"
                "    out = [1] * n\n"
                "    left = 1\n"
                "    for i in range(n):\n"
                "        out[i] = left\n"
                "        left *= nums[i]\n"
                "    right = 1\n"
                "    for i in range(n - 1, -1, -1):\n"
                "        out[i] *= right\n"
                "        right *= nums[i]\n"
                "    return out"
            ),
        },
    ],
    "strings": [
        {
            "title": "Longest Palindromic Substring",
            "difficulty": "Medium",
            "companies": ["Amazon", "Microsoft", "Apple", "Adobe"],
            "statement": (
                "Given a string `s`, return the longest palindromic substring in `s`.\n\n"
                "**Example**: 'babad' → 'bab' (or 'aba')"
            ),
            "hint": "Expand around each centre (n centres odd + n-1 centres even).",
            "starter_code": "def longest_palindrome(s):\n    pass\n",
            "solution": (
                "def longest_palindrome(s):\n"
                "    def expand(l, r):\n"
                "        while l >= 0 and r < len(s) and s[l] == s[r]:\n"
                "            l -= 1; r += 1\n"
                "        return s[l+1:r]\n"
                "    best = ''\n"
                "    for i in range(len(s)):\n"
                "        for sub in (expand(i, i), expand(i, i+1)):\n"
                "            if len(sub) > len(best): best = sub\n"
                "    return best\n"
                "# Time: O(n²)  Space: O(1)"
            ),
        },
    ],
    "hash-tables": [
        {
            "title": "Top K Frequent Elements",
            "difficulty": "Medium",
            "companies": ["Amazon", "Facebook", "Uber", "Yelp"],
            "statement": (
                "Given an integer array `nums` and an integer `k`, return the k most frequent elements.\n\n"
                "**Example**: nums=[1,1,1,2,2,3], k=2 → [1,2]"
            ),
            "hint": "Count with Counter, then bucket sort by frequency, or use heapq.nlargest.",
            "starter_code": "def top_k_frequent(nums, k):\n    pass\n",
            "solution": (
                "from collections import Counter\n"
                "import heapq\n"
                "def top_k_frequent(nums, k):\n"
                "    counts = Counter(nums)\n"
                "    return [x for x, _ in heapq.nlargest(k, counts.items(), key=lambda p: p[1])]\n"
                "# Time: O(n log k)  Space: O(n)"
            ),
        },
        {
            "title": "Subarray Sum Equals K",
            "difficulty": "Medium",
            "companies": ["Facebook", "Google", "Amazon"],
            "statement": (
                "Given an integer array and an integer k, return the **number of contiguous "
                "subarrays** whose sum equals k.\n\n"
                "**Example**: nums=[1,1,1], k=2 → 2"
            ),
            "hint": "Prefix-sum + hash map: for each running sum s, look for (s - k) in the map.",
            "starter_code": "def subarray_sum(nums, k):\n    pass\n",
            "solution": (
                "def subarray_sum(nums, k):\n"
                "    counts = {0: 1}\n"
                "    s = ans = 0\n"
                "    for n in nums:\n"
                "        s += n\n"
                "        ans += counts.get(s - k, 0)\n"
                "        counts[s] = counts.get(s, 0) + 1\n"
                "    return ans"
            ),
        },
    ],
    "stacks-queues": [
        {
            "title": "Min Stack",
            "difficulty": "Medium",
            "companies": ["Amazon", "Bloomberg", "Google", "Uber"],
            "statement": (
                "Design a stack that supports push, pop, top, and retrieving the minimum element in "
                "**constant time**. Implement the MinStack class."
            ),
            "hint": "Keep an auxiliary stack of running minimums alongside the main stack.",
            "starter_code": (
                "class MinStack:\n"
                "    def __init__(self):\n"
                "        pass\n"
                "    def push(self, x): pass\n"
                "    def pop(self): pass\n"
                "    def top(self): pass\n"
                "    def get_min(self): pass\n"
            ),
            "solution": (
                "class MinStack:\n"
                "    def __init__(self):\n"
                "        self.s = []\n"
                "        self.m = []  # mins\n"
                "    def push(self, x):\n"
                "        self.s.append(x)\n"
                "        self.m.append(x if not self.m else min(x, self.m[-1]))\n"
                "    def pop(self):\n"
                "        self.s.pop(); self.m.pop()\n"
                "    def top(self):\n"
                "        return self.s[-1]\n"
                "    def get_min(self):\n"
                "        return self.m[-1]"
            ),
        },
    ],
    "linked-lists": [
        {
            "title": "Reverse Linked List",
            "difficulty": "Easy",
            "companies": ["Amazon", "Facebook", "Microsoft", "Apple", "Adobe"],
            "statement": "Given the head of a singly linked list, reverse the list and return the new head.",
            "hint": "Iterative: keep `prev` and walk forward, flipping `next` pointers.",
            "starter_code": "def reverse_list(head):\n    pass\n",
            "solution": (
                "def reverse_list(head):\n"
                "    prev = None\n"
                "    while head:\n"
                "        nxt = head.next\n"
                "        head.next = prev\n"
                "        prev = head\n"
                "        head = nxt\n"
                "    return prev"
            ),
        },
        {
            "title": "Merge Two Sorted Lists",
            "difficulty": "Easy",
            "companies": ["Amazon", "Apple", "Microsoft", "LinkedIn"],
            "statement": "Merge two sorted linked lists and return the head of the merged list.",
            "hint": "Use a dummy head; pick the smaller of l1/l2 each step.",
            "starter_code": "def merge_two_lists(l1, l2):\n    pass\n",
            "solution": (
                "def merge_two_lists(l1, l2):\n"
                "    class N:  # dummy node type\n"
                "        def __init__(self):\n"
                "            self.next = None\n"
                "    dummy = N()\n"
                "    tail = dummy\n"
                "    while l1 and l2:\n"
                "        if l1.val <= l2.val:\n"
                "            tail.next, l1 = l1, l1.next\n"
                "        else:\n"
                "            tail.next, l2 = l2, l2.next\n"
                "        tail = tail.next\n"
                "    tail.next = l1 or l2\n"
                "    return dummy.next"
            ),
        },
    ],
    "trees": [
        {
            "title": "Validate Binary Search Tree",
            "difficulty": "Medium",
            "companies": ["Amazon", "Facebook", "Microsoft", "Bloomberg"],
            "statement": (
                "Determine if a binary tree is a valid BST: every node's value is strictly greater "
                "than all values in its left subtree and strictly less than all in its right subtree."
            ),
            "hint": "Recurse passing (lo, hi) bounds; every value must lie strictly between them.",
            "starter_code": "def is_valid_bst(root):\n    pass\n",
            "solution": (
                "def is_valid_bst(root, lo=float('-inf'), hi=float('inf')):\n"
                "    if not root: return True\n"
                "    if not (lo < root.val < hi): return False\n"
                "    return (is_valid_bst(root.left, lo, root.val) and\n"
                "            is_valid_bst(root.right, root.val, hi))"
            ),
        },
        {
            "title": "Lowest Common Ancestor (BST)",
            "difficulty": "Medium",
            "companies": ["Amazon", "Facebook", "LinkedIn", "Apple"],
            "statement": (
                "Given a BST and two nodes p and q, return their lowest common ancestor (LCA)."
            ),
            "hint": "Walk down: if both p,q < node go left; if both > go right; otherwise current is LCA.",
            "starter_code": "def lca_bst(root, p, q):\n    pass\n",
            "solution": (
                "def lca_bst(root, p, q):\n"
                "    while root:\n"
                "        if p.val < root.val and q.val < root.val:\n"
                "            root = root.left\n"
                "        elif p.val > root.val and q.val > root.val:\n"
                "            root = root.right\n"
                "        else:\n"
                "            return root"
            ),
        },
    ],
    "searching": [
        {
            "title": "Kth Largest Element in an Array",
            "difficulty": "Medium",
            "companies": ["Facebook", "Amazon", "Google", "LinkedIn"],
            "statement": (
                "Find the kth largest element in an unsorted array.\n\n"
                "**Example**: nums=[3,2,1,5,6,4], k=2 → 5"
            ),
            "hint": "Use a min-heap of size k, or quickselect for O(n) average.",
            "starter_code": "def find_kth_largest(nums, k):\n    pass\n",
            "solution": (
                "import heapq\n"
                "def find_kth_largest(nums, k):\n"
                "    return heapq.nlargest(k, nums)[-1]\n"
                "# Time: O(n log k)  Space: O(k)"
            ),
        },
    ],
    "graphs": [
        {
            "title": "Course Schedule",
            "difficulty": "Medium",
            "companies": ["Amazon", "Facebook", "Google", "Apple"],
            "statement": (
                "There are `numCourses` courses labeled 0..numCourses-1. `prerequisites[i] = [a, b]` "
                "means you must take b before a. Return True if you can finish all courses (no cycle)."
            ),
            "hint": "Detect a cycle in a directed graph (DFS with WHITE/GRAY/BLACK or Kahn's BFS topo sort).",
            "starter_code": "def can_finish(num_courses, prerequisites):\n    pass\n",
            "solution": (
                "from collections import defaultdict, deque\n"
                "def can_finish(num_courses, prerequisites):\n"
                "    g = defaultdict(list)\n"
                "    indeg = [0] * num_courses\n"
                "    for a, b in prerequisites:\n"
                "        g[b].append(a); indeg[a] += 1\n"
                "    q = deque(i for i in range(num_courses) if indeg[i] == 0)\n"
                "    taken = 0\n"
                "    while q:\n"
                "        c = q.popleft(); taken += 1\n"
                "        for nb in g[c]:\n"
                "            indeg[nb] -= 1\n"
                "            if indeg[nb] == 0: q.append(nb)\n"
                "    return taken == num_courses"
            ),
        },
    ],
    "dynamic-programming": [
        {
            "title": "House Robber",
            "difficulty": "Medium",
            "companies": ["Amazon", "LinkedIn", "Google"],
            "statement": (
                "You cannot rob two adjacent houses. Given an array of non-negative house values, "
                "return the maximum amount you can rob."
            ),
            "hint": "dp[i] = max(dp[i-1], dp[i-2] + nums[i]). Use two rolling variables.",
            "starter_code": "def rob(nums):\n    pass\n",
            "solution": (
                "def rob(nums):\n"
                "    prev = curr = 0\n"
                "    for n in nums:\n"
                "        prev, curr = curr, max(curr, prev + n)\n"
                "    return curr"
            ),
        },
        {
            "title": "Word Break",
            "difficulty": "Medium",
            "companies": ["Facebook", "Amazon", "Google", "Bloomberg"],
            "statement": (
                "Given a string `s` and a dictionary `wordDict`, determine if `s` can be segmented "
                "into a space-separated sequence of one or more dictionary words."
            ),
            "hint": "dp[i] = True if s[:i] is breakable. For each i, check all j<i where dp[j] and s[j:i] in dict.",
            "starter_code": "def word_break(s, word_dict):\n    pass\n",
            "solution": (
                "def word_break(s, word_dict):\n"
                "    words = set(word_dict)\n"
                "    n = len(s)\n"
                "    dp = [False] * (n + 1)\n"
                "    dp[0] = True\n"
                "    for i in range(1, n + 1):\n"
                "        for j in range(i):\n"
                "            if dp[j] and s[j:i] in words:\n"
                "                dp[i] = True\n"
                "                break\n"
                "    return dp[n]"
            ),
        },
    ],
    "sdet-patterns": [
        {
            "title": "Flaky Test Diagnosis",
            "difficulty": "Easy",
            "companies": ["Atlassian", "Microsoft", "Google", "Amazon"],
            "statement": (
                "An SDET interviewer shows you a UI test that passes locally but fails 1 in 5 runs in CI. "
                "Name THREE most likely causes and a mitigation for each. (Conceptual — write a short list.)"
            ),
            "hint": "Think: timing/async, shared state, external dependencies, animations, ordering.",
            "starter_code": "# Causes & mitigations:\n# 1.\n# 2.\n# 3.\n",
            "solution": (
                "# 1. Implicit timing race (element checked before render)\n"
                "#    -> use explicit waits (wait_for selector / condition), not sleep().\n"
                "# 2. Shared test data / DB state\n"
                "#    -> seed unique fixtures per test, clean up in teardown, parallel-safe IDs.\n"
                "# 3. External dependency (3rd-party API, time, randomness)\n"
                "#    -> mock the boundary, inject deterministic clock/random, retry idempotent network ops.\n"
                "# Bonus: animations / CSS transitions can intercept clicks — disable in test config."
            ),
        },
    ],
}
