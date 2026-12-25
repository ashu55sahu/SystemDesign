class Solution:
    def GroupAnagrams(self, nums: list, k: int) -> list:
        fq = {}
        for i in nums:
            fq[i] = fq.get(i, 0) + 1
        srting = sorted(fq.items() , key = lambda x:x[1], reverse=True)
        print(srting)
        return[i[0] for i in srting[:k]]

print(Solution().GroupAnagrams([11,11, 11, 11, 22, 22,22, 3,4,5,5], 2))