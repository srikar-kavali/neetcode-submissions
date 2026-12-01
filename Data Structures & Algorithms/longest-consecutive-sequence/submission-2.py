class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        seen = set()
        longest = 0
        count = 0
        for num in nums:
            if num not in seen:
                seen.add(num)
        for i in seen:
            if i - 1 not in seen:
                count = 1
                while i + 1 in seen:
                    count += 1
                    i += 1
            longest = max(longest, count)
        return longest
        