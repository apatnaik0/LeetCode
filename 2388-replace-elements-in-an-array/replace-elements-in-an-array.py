class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        hmap = {}
        l = len(nums)
        for i in range(l):
            hmap[nums[i]] = i

        for i,j in operations:
            nums[hmap[i]] = j
            hmap[j] = hmap[i]
            del hmap[i]

        return nums