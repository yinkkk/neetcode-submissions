class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        nums.sort()  # 先原地排序，nums 本身改变了
        l = len(nums)  # 再获取 nums 的长度
        
        for i in range(l - 1): 
            if nums[i] == nums[i+1]:
                return True
        return False

        