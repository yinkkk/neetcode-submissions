from collections import defaultdict

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # 用空间换时间
        meet_set = defaultdict(lambda:-1)
        for idx in range(len(nums)):
            val = nums[idx]
            if ( meet_set[val] == -1 ):
                meet_set[val] = idx
                meet_set[target - val] = idx
            else: 
                return [meet_set[val] , idx]