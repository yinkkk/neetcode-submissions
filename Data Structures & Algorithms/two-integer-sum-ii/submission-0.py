class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        # 时间换空间，O(1)  val1 , val2 = target - val2  
        left , right = 0 , len(numbers)-1
        while (left < right):
            two_sum = numbers[left] + numbers[right]
            if two_sum == target:
                return [left+1,right+1]
            elif two_sum < target:
                left += 1
                continue
            else:
                right -= 1
                continue