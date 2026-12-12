class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        maxi = 0
        maxi2 = 0

        for num in nums:
            if abs(num) > maxi:
                maxi2 = maxi
                maxi = abs(num)
            elif abs(num) > maxi2:
                maxi2 = abs(num)

        return maxi*maxi2*100000