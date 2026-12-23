class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        length = len(nums)
        ans = [1] * length
        pre_product = 1
        post_product = 1

        for idx in range(length):
            post_idx = length - idx - 1

            ans[idx] *= pre_product
            ans[post_idx] *= post_product

            pre_product *= nums[idx]
            post_product *= nums[post_idx]

        return ans
            

        