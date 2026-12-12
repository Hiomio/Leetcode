class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        a=max(map(abs,nums))
        if a in nums:
            nums.remove(a)
        else:
            nums.remove(-a)
        b=max(map(abs,nums))
        return a * b * 10**5