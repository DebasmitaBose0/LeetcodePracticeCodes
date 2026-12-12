class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        first = 0
        second = 0

        for num in nums:
            val = abs(num)
            if val > first:
                second = first
                first = val
            elif val > second:
                second = val

        return first * second * 100000