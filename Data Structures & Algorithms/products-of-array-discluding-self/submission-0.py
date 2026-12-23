from collections import defaultdict

class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        pre_product = 1
        post_product = 1
        length = len(nums)
        ans = [None]*length
        pairs = defaultdict(lambda:[1,1])
        # ans product = pre_pro [idx] * post_pro [idx]
        for idx in range(length):
            pre_idx = idx
            post_idx = length - idx - 1
            pairs[pre_idx][0] = pre_product
            pairs[post_idx][1] = post_product
            pre_product *= nums[pre_idx] 
            post_product *= nums[post_idx]
            ans[pre_idx] = pairs[pre_idx][0] * pairs[pre_idx][1]
            ans[post_idx] = pairs[post_idx][0]* pairs[post_idx][1]
        return ans
            

        