# defaultdict int - > int
# time Complexity 
# 空间复杂度 
from collections import defaultdict

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # 遍历 nums ,得到 一个记录 val 和 times的dict 
        counts = defaultdict(int)
        for num in nums:
            counts[num] += 1
        counts_num_desc = sorted(counts , key=counts.get, reverse=True )    
        # 然后取出最高的k个 
        return counts_num_desc[:k]
        # 维护一个list ， 这个list 按照 frequency 作为 idx
        