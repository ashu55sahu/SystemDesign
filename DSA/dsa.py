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
# PYTHON UTILITIES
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

number_generator = (number for number in range(10))

# =============================================================================
# 1. HASHMAP / DICTIONARY
# =============================================================================

# 1. LEETCODE 1 - TWO SUM
    #Hash Map → Calculate Complement → Check if Seen → Return Indices → Otherwise Store Current Value.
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

# 2. LEETCODE 387 - FIRST UNIQUE CHARACTER IN A STRING
#   Count Frequencies → Traverse Characters in Original Order → Find First Frequency = 1 → Return Index.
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

# 3. LEETCODE 242 - VALID ANAGRAM
#   Count Character Frequencies in Both Strings → Compare Counts → Return True if Equal.
def anagram(s: str, target: str) -> bool:
    return Counter(s) == Counter(target)

# print(anagram("listen", "silent")

# 4. LEETCODE 49 - GROUP ANAGRAMS
#    Sort Each Word → Use Sorted Word as Dictionary Key → Group Matching Words → Return Groups.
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

# 5. LEETCODE 347 - TOP K FREQUENT ELEMENTS
#Count Frequencies → Sort by Frequency Descending → Extract Keys → Return First K Elements
class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        fq = {}
        for i in nums:
            fq[i] = fq.get(i, 0) +1
        srt_list = sorted(fq.items(), key= lambda item:item[1] , reverse = True)
        key_list = [item[0] for item in srt_list]
        return key_list[:k]
# print(Solution().topKFrequent([1,1,1,2,2,3], k = 2))

# =============================================================================
# 2. TWO POINTERS
# =============================================================================

# 6. REVERSE LIST
# Coding exercise: Reverse a list.
def reverse_list(nums: list) -> list:
    return nums[::-1]

# print(reverse_list([1, 2, 3, 4, 5, 6, 7]))

# 7. REVERSE LIST IN PLACE
# Coding exercise: Reverse a list in place using two pointers.
def reverse_list_in_place(nums: list) -> list:
    left = 0
    right = len(nums) - 1
    while left < right:
        nums[left], nums[right] = nums[right], nums[left]
        left += 1
        right -= 1
    return nums

# print(reverse_list_in_place([1, 2, 3, 4, 5, 6, 7]))

# 8. LEETCODE 167 - TWO SUM II - INPUT ARRAY IS SORTED
#Two Pointers → Calculate Sum → Move Left if Sum Too Small → Move Right if Too Large → Return Indices if Equal.
#Find two numbers such that they add up to a specific target number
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
                return [left,right]
# print(Solution().twoSum(numbers = [2,7,11,15], target = 9))

# 9. LEETCODE 11 - CONTAINER WITH MOST WATER
#Two Pointers → Calculate Area → Update Maximum Area → Move Shorter Height Pointer → Repeat until pointers meet.
class Solution:
    def maxArea(self, height: list[int]) -> int:
        left,right = 0, len(height)-1
        new_area = 0
        while left<right:
            area = min(height[left], height[right]) * (right - left )
            if height[left] < height[right]:
                left +=1
            else:
                right -=1
            new_area = max(new_area, area)
        return new_area
# print(Solution().maxArea([1,8,6,2,5,4,8,3,7]))

# 10. LEETCODE 125 - VALID PALINDROME
# remove non alphanumeric.
class Solution:
    def isPalindrome(self, s: str) -> bool:
        clean = "".join(i.lower() for i in s if i.isalnum())
        if clean==clean[::-1]:
            return True
        else:
            return False
print(Solution().isPalindrome("A man, a plan, a canal: Panama"))

# =============================================================================
# 3. SLIDING WINDOW
# =============================================================================

# 11. MAXIMUM SUM SUBARRAY
# Coding exercise: Maximum sum of a fixed-size subarray.
def max_sum(lst: list, k: int) -> int:
    maximum = 0
    for index in range(len(lst) - k + 1):
        total = sum(lst[index:index + k])
        maximum = max(maximum, total)
    return maximum

print(max_sum([2, 1, 5, 1, 3, 2], 3))

# 12. LEETCODE 325 - MAXIMUM SIZE SUBARRAY SUM EQUALS K
#   Nested Loops → Calculate Running Sum for Each Start → Check Sum = K → Update Maximum Length.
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

# 13. TYPES OF SLIDING WINDOW
# Coding exercise: Fixed-size and variable-size sliding-window examples.
# A. Fixed-Size Sliding Window
def max_sum(lst: list, k: int) -> int:
    max_sum = sum(lst[:k])
    window_sum = max_sum
    for right in range(k, len(lst)):
        window_sum += lst[right]
        window_sum -= lst[right-k]
        max_sum = max(max_sum, window_sum)
    return max_sum

# 14. LEETCODE 3 - LONGEST SUBSTRING WITHOUT REPEATING CHARACTERS
def lengthOfLongestSubstring(self, s: str) -> int:
    left = 0
    seen = set()
    max_len = 0
    for right in range(len(s)):
        while s[right] in seen:
            seen.remove(s[left])
            left += 1
        seen.add(s[right])
        max_len = max(max_len, right -left +1)
    return max_len
# print(lengthOfLongestSubstring('abcabcbb'))

# LEETCODE 424. Longest Repeating Character Replacement
class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        left = 0
        fq = {}
        max_length = 0
        for right in range(len(s)):
            fq[s[right]] = fq.get(s[right] , 0) +1
            while (right - left + 1) - max(fq.values()) > k:
                fq[s[left]] -=1
                left +=1
            max_length = max(max_length, right - left + 1)
        return max_length
# print(Solution().characterReplacement(s = "AABABBA", k = 1))

# 15. LEETCODE 643 - MAXIMUM AVERAGE SUBARRAY I
class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        max_sum = sum(nums[:k])
        window_sum = max_sum

        for right in range(k, len(nums)):
            window_sum = window_sum + nums[right] - nums[right-k]
            max_sum = max(max_sum, window_sum)
        return max_sum/k
# print(Solution().findMaxAverage(nums = [1,12,-5,-6,50,3], k = 4))

# 16. LEETCODE 219 - CONTAINS DUPLICATE II
# Two different indices i and j contain the same value.
# The distance between their indices is at most k.
# Hint : Sliding Window + Set
class Solution:
    def containsNearbyDuplicate(self, nums: list[int], k: int) -> bool:
        seen = set()
        for i in range(len(nums)):
            if nums[i] in seen:
                return True
            seen.add(nums[i])
            if i >= k:
                seen.remove(nums[i - k])
        return False
print(Solution().containsNearbyDuplicate(nums = [1,2,3,1], k = 3))
# =============================================================================
# 4. STACK
# =============================================================================

# 17. LEETCODE 20 - VALID PARENTHESES
#   Stack → Push Opening Brackets → Match and Pop Closing Brackets → Return True if Stack Empty.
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

# =============================================================================
# 5. RECURSION
# =============================================================================

# 18. LEETCODE 341 - FLATTEN NESTED LIST ITERATOR
def flatten(nums: list) -> list:
    result = []
    for num in nums:
        if isinstance(num, list):
            result.extend(flatten(num))
        else:
            result.append(num)
    return result

# print(flatten([1, [2, 3], [4, [5, 6]], 7]))

# =============================================================================
# 6. SORTING
# =============================================================================

# 19. BUBBLE SORT
# Coding exercise: Sort a list using bubble sort.
def bubble_sort(nums: list) -> list:
    result = nums.copy()
    for i in range(len(result)):
        for j in range(len(result) - i - 1):
            if result[j] > result[j + 1]:
                result[j], result[j + 1] = result[j + 1], result[j]
    return result

# print(bubble_sort([10, 5, 20, 8, 20, 15]))

# 20. SIMPLE SORT
# Coding exercise: Sort a list by repeatedly selecting the minimum.
def simple_sort(arr: list) -> list:
    remaining = arr.copy()
    sorted_list = []
    while remaining:
        smallest = min(remaining)
        sorted_list.append(smallest)
        remaining.remove(smallest)
    return sorted_list

# print(simple_sort([64, 34, 25, 12, 22]))

# 21. LEETCODE 12 - INTEGER TO ROMAN
    # Find Largest → Append → Subtract → Repeat
class Solution:
    def intToRoman(self, num: int) -> str:
        roman = {
            1000:"M",900:"CM",500:"D",400:'CD',100:'C',90:"XC",
            50:"L",40:'XL',10:"X",9:"IX",5:"V",4:'IV',1:"I"
        }
        result = ""
        for key in roman:
            while num >= key:
                result = result + roman[key] 
                num -= key
        return result       
# print(Solution().intToRoman(num = 3749))

# 22. 3Sum
    #Sort → Use a for loop → Two Pointers → Check Sum → Move Pointers → Skip Duplicates.
# 23. Squares of a Sorted Array
    #Pattern: Two Pointers (Opposite Direction)
    #Compare Squares at Both Ends → Store Larger at End → Move Selected Pointer → Repeat.