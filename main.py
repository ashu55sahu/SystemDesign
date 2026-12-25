from collections import Counter
from functools import wraps

""" Big O - Fast to Slow
1. O(1) — Constant (Fastest)
2. O(log n) — Logarithmic
3. O(n) — Linear (e.g., a single for loop)
4. O(n log n) — Linearithmic (e.g., sorted() or list.sort())
5. O(n^2) — Quadratic (e.g., nested for loops)
"""
# =============================================================================
# DECORATOR
# =============================================================================

def decorator_log(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"STARTED {func.__name__}")
        result = func(*args, **kwargs)
        print(f"COMPLETED {func.__name__}")
        return result
    return wrapper

# @decorator_log
# def add(x, y):
#     print(x + y)

# =============================================================================
# GENERATOR
# =============================================================================

number_generator = (number for number in range(10))

# =============================================================================
# MAXIMUM SUM SUBARRAY
# =============================================================================

def max_sum(lst: list, k: int) -> int:
    maximum = 0
    for index in range(len(lst) - k + 1):
        total = sum(lst[index:index + k])
        maximum = max(maximum, total)
    return maximum

# print(max_sum([2, 1, 5, 1, 3, 2], 3))

# =============================================================================
# BUBBLE SORT
# =============================================================================

def bubble_sort(nums: list) -> list:
    result = nums.copy()
    for i in range(len(result)):
        for j in range(len(result) - i - 1):
            if result[j] > result[j + 1]:
                result[j], result[j + 1] = result[j + 1], result[j]
    return result

# print(bubble_sort([10, 5, 20, 8, 20, 15]))

# =============================================================================
# SIMPLE SORT
# =============================================================================

def simple_sort(arr: list) -> list:
    remaining = arr.copy()
    sorted_list = []
    while remaining:
        smallest = min(remaining)
        sorted_list.append(smallest)
        remaining.remove(smallest)
    return sorted_list

# print(simple_sort([64, 34, 25, 12, 22]))

# =============================================================================
# REVERSE LIST
# =============================================================================

def reverse_list(nums: list) -> list:
    return nums[::-1]

# print(reverse_list([1, 2, 3, 4, 5, 6, 7]))

def reverse_list_in_place(nums: list) -> list:
    left = 0
    right = len(nums) - 1
    while left < right:
        nums[left], nums[right] = nums[right], nums[left]
        left += 1
        right -= 1
    return nums

# print(reverse_list_in_place([1, 2, 3, 4, 5, 6, 7]))

# =============================================================================
# COMPLETED LEETCODE DSA QUESTIONS
# =============================================================================

# 1. TWO SUM - LEETCODE 1
def two_sum(lst: list, target: int):
    seen = {}
    for index, value in enumerate(lst):
        needed = target - value
        if needed not in seen:
            seen[value] = index
        else:
            return seen[needed], index
    return None

# print(two_sum([2, 7, 11, 15], 22))

# 2. FIRST UNIQUE CHARACTER IN A STRING - LEETCODE 387
def first_unique(lst):
    frequency = {}
    for value in lst:
        frequency[value] = frequency.get(value, 0) + 1
    ordered = sorted(frequency.items(), key=lambda item: item[1])
    for value, count in ordered:
        if count == 1:
            return value
    return None

# print(first_unique("aabbcde"))

# 3. VALID PARENTHESES - LEETCODE 20
def valid_paren(lst: str) -> bool:
    close_to_open = {")": "(", "}": "{", "]": "["}
    stack = []
    for character in lst:
        if character in close_to_open:
            popped = stack.pop() if stack else None
            if close_to_open[character] != popped:
                return False
        else:
            stack.append(character)
    return not stack

# print(valid_paren("(){}[]"))

# 4. VALID ANAGRAM - LEETCODE 242
def anagram(s: str, target: str) -> bool:
    return Counter(s) == Counter(target)

# print(anagram("listen", "silent")

# 5. Group ANAGRAM
class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        grp = {}
        for i in strs:
            srted = ''.join(sorted(i))
            if srted in grp:
                grp[srted].append(i)
            else:
                grp[srted] = [i]
        return [x for x in grp.values()]
# print(Solution().groupAnagrams(["eat","tea","tan","ate","nat","bat"]))

# 6. SUBARRAY SUM EQUALS K - LEETCODE 560
def longest_subarray(nums: list, k: int) -> int:
    max_length = 0
    for start in range(len(nums)):
        total = 0
        for end in range(start, len(nums)):
            total += nums[end]
            if total == k:
                max_length = max(max_length, end - start + 1)
    return max_length

# print(longest_subarray([1, 2, 3, 4, 5], 9))

# 7. FLATTEN NESTED LIST ITERATOR - LEETCODE 341
def flatten(nums: list) -> list:
    result = []
    for num in nums:
        if isinstance(num, list):
            result.extend(flatten(num))
        else:
            result.append(num)
    return result

# print(flatten([1, [2, 3], [4, [5, 6]], 7]))

# 8. Top K Frequent Elements
class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        fq = {}
        for i in nums:
            fq[i] = fq.get(i, 0) +1
        srt_list = sorted(fq.items(), key= lambda item:item[1] , reverse = True)
        key_list = [item[0] for item in srt_list]
        return key_list[:k]
print(Solution().topKFrequent([1,1,1,2,2,3], k = 2))

# 9. Two Sum II - Input Array Is Sorted
class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        left, right = 0, len(numbers)-1
        while left<right:
            total = numbers[left] + numbers[right]
            if total > target:
                right -=1
            elif total < target:
                    left += 1
            else:
                return [left +1,right +1]

# print(Solution().twoSum(numbers = [2,7,11,15], target = 9))