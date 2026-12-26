class Solution:
    def threeSumClosest(self, nums: list[int], target: int) -> int:
        n = len(nums)
        closest = float('inf')
        nums.sort()

        for k in range(n-2):
            i = k+1
            j = n-1

            while(i < j):
                sum = nums[k] + nums[i] + nums[j]
                if(abs(target - sum) < abs(target - closest)):
                    closest = sum
                if(sum < target):
                    i += 1
                else:
                    j -= 1
        return closest
                    
        