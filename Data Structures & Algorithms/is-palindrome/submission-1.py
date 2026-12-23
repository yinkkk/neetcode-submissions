class Solution:
    def isPalindrome(self, s: str) -> bool:
        left, right = 0, len(s) - 1

        while left < right:
            while left < right and not s[left].isalnum():
                left += 1

            while left < right and not s[right].isalnum():
                right -= 1

            if s[left].lower() != s[right].lower():
                return False

            left += 1
            right -= 1

        return True
            

"""
小卡，问题出在内层 while 缺少边界检查，导致指针越界。

直接给两个内层循环加上 left < right：
class Solution:
    def isPalindrome(self, s: str) -> bool:
        left, right = 0, len(s) - 1

        while left < right:
            while left < right and not s[left].isalnum():
                left += 1

            while left < right and not s[right].isalnum():
                right -= 1

            if s[left].lower() != s[right].lower():
                return False

            left += 1
            right -= 1

        return True

两个关键点：
- left < right：两个指针相遇时，剩下一个字符，天然满足回文条件。
- and 的短路求值：左侧条件不成立时，不会访问右侧的 s[left] 或 s[right]。
全空格、全标点、空字符串均能正确返回 True。

时间复杂度 \(O(n)\)，空间复杂度 \(O(1)\)。
"""
        
