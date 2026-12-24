class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        mp = {}
        for i in range(len(nums)):
            remain = target - nums[i]
            if remain in mp:
                return [mp[remain], i]
            mp[nums[i]] = i
        return []