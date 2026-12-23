class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        length = 0
        s = set(nums)
        for num in s:
            if (num - 1) not in s:
                new_len = 1
                while (num + 1) in s:
                    new_len += 1
                    num += 1
                length = max( length, new_len )
        return length