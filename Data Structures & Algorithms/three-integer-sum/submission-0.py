class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()  # 1. 先排序，方便去重和双指针移动
        ans = []
        n = len(nums)
        
        for i in range(n - 2):
            # 如果最小的数都大于 0，后面不可能凑出 0 了
            if nums[i] > 0:
                break
            # 去重：如果当前数和前一个数一样，跳过
            if i > 0 and nums[i] == nums[i - 1]:
                continue
                
            left, right = i + 1, n - 1
            while left < right:
                total = nums[i] + nums[left] + nums[right]
                if total < 0:
                    left += 1
                elif total > 0:
                    right -= 1
                else:
                    ans.append([nums[i], nums[left], nums[right]])
                    # 找到一组解后，跳过重复的 left 和 right
                    while left < right and nums[left] == nums[left + 1]:
                        left += 1
                    while left < right and nums[right] == nums[right - 1]:
                        right -= 1
                    left += 1
                    right -= 1
                    
        return ans
