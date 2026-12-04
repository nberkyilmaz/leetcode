class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        nums_map = {}
        final = []
        for i in range(len(nums)):
            if (target - nums[i]) in nums_map:
                final = [i, nums_map[target - nums[i]]]
            nums_map[nums[i]] = i
        return final
